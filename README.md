<p align="center"><a href="https://jucha.info/"><img src="docs/images/brand-mark.svg" width="84" alt="주차의 민족 로고"></a></p>

<h1 align="center">주차의 민족</h1>

강남역에 한 시간 주차하려면 어디에 차를 대는 게 좋을까요? 주차의 민족은 목적지 주변 주차장의 **예상 요금**과 **주차 후 걸어갈 거리**를 한눈에 비교할 수 있는 모바일 웹 서비스입니다.

[주차의 민족 바로가기](https://jucha.info/)

<p align="center">
  <img src="docs/images/compare.png" width="330" alt="강남역 2호선 주변 주차장을 거리순으로 정렬한 지도와 추천 목록. 각 후보의 한 시간 예상 요금, 도보 거리와 시간이 함께 보입니다." />
</p>

## 주변 주차장 찾기

익숙한 동네라면 홈 지도를 움직여 주변 주차장을 둘러보세요. 무료 주차장만 보거나 기계식 주차장을 제외할 수 있습니다. 찾아갈 곳이 정해졌다면 장소 이름을 검색하고, 지도를 움직여 목적지를 지정하세요.

| 지도에서 바로 둘러보기 | 검색한 목적지의 위치 확인하기 |
| :---: | :---: |
| <img src="docs/images/home-map.png" width="290" alt="주변 주차장 마커와 무료 주차장, 기계식 제외, 공영 주차장 필터가 있는 홈 지도" /> | <img src="docs/images/destination.png" width="290" alt="강남역 2호선를 검색한 뒤 지도에서 목적지를 확정하는 화면" /> |

## 주차장 비교하고 길찾기

목적지를 정하면 방문 시간에 맞춰 주변 주차장의 예상 요금과 도보 거리를 보여줍니다. 덜 걷고 싶다면 **거리순**, 요금을 먼저 보고 싶다면 **가격순**으로 살펴보세요. 마음에 드는 주차장의 상세 정보를 열면 기본 요금과 운영시간도 확인할 수 있습니다. **길찾기**를 누르면 네이버 지도, 카카오맵, 티맵 중 사용할 앱을 고를 수 있습니다.

| 주차 요금과 운영시간 확인하기 | 평소 쓰는 지도 앱으로 길찾기 |
| :---: | :---: |
| <img src="docs/images/detail.png" width="290" alt="시계탑빌딩 주차장의 한 시간 예상 요금, 기본 요금, 도보 거리와 운영시간" /> | <img src="docs/images/navigation.png" width="290" alt="시계탑빌딩까지 안내할 지도 앱을 선택하는 화면" /> |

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

| 디렉터리 | 역할 |
| --- | --- |
| `client/` | 프론트엔드 애플리케이션입니다. |
| `server/` | 백엔드 애플리케이션입니다. |
| `infra/` | 인프라, 배포, 환경 설정을 관리합니다. |
| `docs/` | 팀 컨벤션과 운영 문서를 관리합니다. |

## 협업 규칙

- Git Flow를 사용합니다. 작업 브랜치는 `develop`에 병합하고, 릴리스는 `develop`에서 `main`으로 병합합니다.
- `develop`은 개발 서버 브랜치이고, `main`은 운영 서버 브랜치입니다.
- 작업 브랜치는 GitHub 닉네임을 접두사로 사용합니다. 태스크가 있으면 `<github-nickname>/tsk-<number>`, 없으면 `<github-nickname>/<short-description>` 형식으로 만듭니다.
- AngularJS 커밋 컨벤션과 Airbnb JavaScript 스타일 가이드를 따릅니다.
- `.github/pull_request_template.md` 템플릿으로 PR을 작성하고, 병합 전에 리뷰를 요청합니다.

작업을 시작하기 전에 [팀 컨벤션](docs/team-conventions.md)을 확인하세요. 인프라 구성과 개발 서버 배포 정보는 [인프라 README](infra/README.md)에서 확인합니다.
