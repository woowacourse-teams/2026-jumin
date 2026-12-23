import os
from pathlib import Path
import subprocess
import tempfile
import unittest

REPOSITORY = Path(__file__).resolve().parents[3]


class ObservabilityOrderingTest(unittest.TestCase):
    def test_app_deployment_does_not_modify_monitoring(self):
        for environment in ('dev', 'prod'):
            workflow = (REPOSITORY / f'.github/workflows/server-{environment}-cd.yml').read_text()
            self.assertNotIn('deploy-alloy.sh', workflow)
            self.assertNotIn('install-credentials.sh', workflow)


# 실제 수집기 배포 셸을 임시 경로에서 실행하고 Docker와 권한 변경만 대체한다.
class AlloyConfigurationTest(unittest.TestCase):
    def render(self, environment):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            binary = root / 'bin'
            binary.mkdir()
            for name in ('sudo', 'docker'):
                path = binary / name
                path.write_text('#!/bin/sh\nexit 0\n')
                path.chmod(0o755)
            (root / 'ingest_password').write_text('test-password')
            source = (REPOSITORY / 'infra/observability/scripts/deploy-alloy.sh').read_text()
            source_dir = REPOSITORY / 'infra/observability/alloy'
            source = '\n'.join(
                f'source_dir="{source_dir}"' if line.startswith('source_dir=') else line
                for line in source.splitlines()
            ).replace('root=/opt/jumin-alloy', f'root="{root}"')
            script = root / 'deploy-alloy.sh'
            script.write_text(source)

            result = subprocess.run(
                ['bash', str(script), environment], capture_output=True, text=True,
                env=dict(os.environ, PATH=str(binary) + os.pathsep + os.environ['PATH']),
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            return (root / 'config/config.alloy').read_text()

    def test_dev_scrapes_single_backend_directly(self):
        config = self.render('dev')

        self.assertIn('__address__ = "127.0.0.1:8080"', config)
        self.assertIn('matches    = "CONTAINER_NAME=jumin-backend-dev"', config)
        self.assertNotIn('backend-dev-blue', config)
        self.assertNotIn('backend-dev-green', config)
        self.assertNotIn('__BACKEND_', config)

    def test_prod_scrapes_active_slot_through_proxy_and_collects_both_logs(self):
        config = self.render('prod')

        self.assertIn('__address__ = "127.0.0.1:18080"', config)
        for name in ('jumin-backend-prod', 'jumin-backend-prod-blue', 'jumin-backend-prod-green'):
            self.assertIn(f'CONTAINER_NAME={name}', config)
        self.assertNotIn('__BACKEND_', config)


if __name__ == '__main__':
    unittest.main()
