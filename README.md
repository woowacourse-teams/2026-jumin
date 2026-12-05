<p align="center">
  <a href="https://jucha.info/"><img src="client/assets/og/og-default.png" width="720" alt="주차의 민족 — 주차장을 찾는 가장 간단한 방법" /></a>
</p>

<p align="center"><strong>목적지 주변의 예상 주차 요금과 도보 거리를 비교하고, 주차할 곳을 고르세요.</strong></p>
<p align="center"><a href="https://jucha.info/">주차의 민족 바로가기 ↗</a></p>

## 주차장 찾기부터 길찾기까지

|                                                 목적지 선택                                                 |                                                        주차장 비교                                                        |                                                상세 확인                                                 |                                                     길찾기                                                      |
| :---------------------------------------------------------------------------------------------------------: | :-----------------------------------------------------------------------------------------------------------------------: | :------------------------------------------------------------------------------------------------------: | :-------------------------------------------------------------------------------------------------------------: |
| [![강남역 2호선을 검색해 목적지를 지정하는 화면](docs/images/destination.png)](docs/images/destination.png) | [![강남역 주변 주차장의 한 시간 예상 요금과 도보 거리를 비교하는 화면](docs/images/compare.png)](docs/images/compare.png) | [![시계탑빌딩 주차장의 요금과 운영시간을 확인하는 화면](docs/images/detail.png)](docs/images/detail.png) | [![시계탑빌딩 주차장까지 안내할 지도 앱을 고르는 화면](docs/images/navigation.png)](docs/images/navigation.png) |

## 기술 스택

### 프론트엔드

<img src="docs/images/stack-frontend.svg" width="560" alt="React, TypeScript, TanStack Query, Webpack">

### 백엔드

<img src="docs/images/stack-backend.svg" width="560" alt="Java 21, Spring Boot, PostgreSQL, Redis">

### 인프라 · 배포

<img src="docs/images/stack-infra.svg" width="560" alt="Amazon EC2, Amazon S3, CloudFront, Docker, NGINX, GitHub Actions">

백엔드 애플리케이션은 EC2에서 Docker 컨테이너로 실행합니다. 프론트엔드 빌드 파일은 S3에 배포하고 CloudFront로 제공합니다.

### 운영 · 분석

<img src="docs/images/stack-ops.svg" width="560" alt="GA4, Microsoft Clarity, Sentry, Grafana">

GA4로 사용자 행동 이벤트를 집계하고 Clarity 세션 녹화로 실제 화면 이용 흐름을 살펴봅니다. Sentry로 프론트엔드 오류를 추적하고 Grafana로 서버 지표를 확인합니다.

## 멤버

<table>
  <tr>
    <td align="center"><a href="https://github.com/gamjaismine02"><img src="https://github.com/gamjaismine02.png?size=100" width="100px;" alt="피트 프로필"/><br /><sub><b>피트</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/yuncic"><img src="https://github.com/yuncic.png?size=100" width="100px;" alt="찰리 프로필"/><br /><sub><b>찰리</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/Eian1106"><img src="https://github.com/Eian1106.png?size=100" width="100px;" alt="이안 프로필"/><br /><sub><b>이안</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/haeyoon1"><img src="https://github.com/haeyoon1.png?size=100" width="100px;" alt="카키 프로필"/><br /><sub><b>카키</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/bhoon716"><img src="https://github.com/bhoon716.png?size=100" width="100px;" alt="로치 프로필"/><br /><sub><b>로치</b></sub></a><br /></td>
  </tr>
</table>

## 레포지토리 구조

| 디렉터리  | 역할                                  |
| --------- | ------------------------------------- |
| `client/` | 프론트엔드 애플리케이션입니다.        |
| `server/` | 백엔드 애플리케이션입니다.            |
| `infra/`  | 인프라, 배포, 환경 설정을 관리합니다. |
| `docs/`   | 팀 컨벤션과 운영 문서를 관리합니다.   |

## 협업 규칙

- Git Flow를 사용합니다. 작업 브랜치는 `develop`에 병합하고, 릴리스는 `develop`에서 `main`으로 병합합니다.
- `develop`은 개발 서버 브랜치이고, `main`은 운영 서버 브랜치입니다.
- 작업 브랜치는 GitHub 닉네임을 접두사로 사용합니다. 태스크가 있으면 `<github-nickname>/tsk-<number>`, 없으면 `<github-nickname>/<short-description>` 형식으로 만듭니다.
- AngularJS 커밋 컨벤션과 Airbnb JavaScript 스타일 가이드를 따릅니다.
- `.github/pull_request_template.md` 템플릿으로 PR을 작성하고, 병합 전에 리뷰를 요청합니다.

작업을 시작하기 전에 [팀 컨벤션](docs/team-conventions.md)을 확인하세요. 인프라 구성과 개발 서버 배포 정보는 [인프라 README](infra/README.md)에서 확인합니다.
