<p align="center">
  <a href="https://jucha.info/"><img src="client/assets/og/og-default.png" width="720" alt="주차의 민족 — 주차장을 찾는 가장 간단한 방법" /></a>
</p>

<p align="center"><strong>목적지만 입력하세요. 주변 주차장을 최대 세 곳까지 추천해 드려요.</strong></p>

<p align="center"><a href="https://jucha.info/">주차의 민족 바로가기 ↗</a></p>

## 주차장 찾기

<table>
  <tr>
    <th width="33%" align="center">목적지로 추천받기</th>
    <th width="33%" align="center">지도에서 바로 찾기</th>
    <th width="33%" align="center">지도 확대·축소 (LOD)</th>
  </tr>
  <tr>
    <td align="center"><a href="docs/images/recommend.gif"><img src="docs/images/recommend.gif" width="250" alt="강남역 2호선을 검색하고 목적지를 확정한 뒤, 추천 주차장의 예상 요금과 도보 거리를 확인하고 길찾기 앱을 선택하는 모습"></a></td>
    <td align="center"><a href="docs/images/explore.gif"><img src="docs/images/explore.gif" width="250" alt="강남역 주변 지도를 옮긴 뒤 주차장 마커를 눌러 요금과 운영시간을 여는 모습"></a></td>
    <td align="center"><a href="docs/images/zoom.gif"><img src="docs/images/zoom.gif" width="250" alt="강남역 지도를 한 단계 확대하면 작은 점들이 주차장 마커로 바뀌고, 다시 축소하면 대표 마커와 작은 점이 함께 보이는 모습"></a></td>
  </tr>
  <tr>
    <td valign="top">목적지를 정하면 추천 주차장이 나타나요. 마음에 드는 곳을 골라 길찾기를 시작하세요.</td>
    <td valign="top">지도를 움직여 주변 주차장을 찾아보세요. 마커를 누르면 요금과 운영시간을 확인할 수 있어요.</td>
    <td valign="top">넓게 보면 대표 주차장은 큰 마커로, 나머지는 작은 점으로 보여요. 한 단계 확대하면 작은 점도 큰 마커로 바뀌어요.</td>
  </tr>
</table>

## 인프라 아키텍처

[![주차의 민족 운영 구조. CloudFront가 정적 파일과 API 요청을 분기하고, 별도 관측 서버가 지표와 로그를 수집합니다. 하단에는 프론트엔드 배포와 백엔드 블루·그린 전환 과정을 표시했습니다.](docs/images/architecture.png)](docs/images/architecture.png)

[Excalidraw 도식](docs/images/architecture.excalidraw) · [문구 편집용 원본](docs/images/architecture-editable.excalidraw) · [운영 배포 문서](infra/deployment.md) · [로그와 지표 수집](infra/README.md)

## 기술 스택

### 프론트엔드

<img src="docs/images/stack-frontend.svg" width="560" alt="React, TypeScript, TanStack Query, Webpack">

### 백엔드

<img src="docs/images/stack-backend.svg" width="560" alt="Java 21, Spring Boot, PostgreSQL, Redis">

### 인프라 · 배포

<img src="docs/images/stack-infra.svg" width="560" alt="Amazon EC2, Amazon S3, CloudFront, Docker, NGINX, GitHub Actions">

### 운영 · 분석

<img src="docs/images/stack-ops.svg" width="560" alt="GA4, Microsoft Clarity, Sentry, Grafana">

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
