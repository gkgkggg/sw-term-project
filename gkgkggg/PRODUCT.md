# PhotoSketch
<!-- impeccable:product-schema: 1 -->

## Platform
web

## Purpose
Group 65 오픈소스 SW 개별 프로젝트. 사용자가 사진을 세 가지 드로잉 스타일로 바꾸고
원본과 결과를 비교한 뒤 PNG로 저장한다. 동일한 파이프라인의 CLI도 제공한다.

## Audience
사진 변환을 시도하는 일반 사용자와 OpenCV 이미지 처리를 공부하는 학생.

## Scope and assumptions
사용자는 프로젝트 주제 선택을 위임했다. PhotoSketch라는 주제와 로컬 브라우저 화면은
제작자가 정한 구현 선택이다. Windows/Python 3.12, 로그인 없이 로컬 실행을 기준으로 한다.
외부 AI API, 클라우드 저장, 회원가입은 사용하지 않는다. 최대 긴 변 2200px로 처리한다.

## Stack
Python, Flask, OpenCV, NumPy, HTML/CSS/JavaScript. 별도 프런트엔드 빌드 없음.

## Success
샘플 및 사용자가 고른 사진 변환, 설정 조절, 원본 비교, PNG 저장이 모두 동작하고
새 환경에서 README 명령만으로 실행할 수 있어야 한다.
