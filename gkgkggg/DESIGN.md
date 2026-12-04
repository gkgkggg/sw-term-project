# PhotoSketch design

Mode: Operate. 낮 시간 노트북 브라우저에서 사진 결과를 비교하는 사용 장면을 기준으로 한다.
연한 종이색 작업 영역과 짙은 초록 제어 영역을 사용하고, 사진 자체에 가장 큰 면적을 준다.
표준 버튼·라디오·슬라이더를 사용한다. 핵심 상호작용은 같은 위치에서 원본과 결과를
가르는 비교 슬라이더다. 브랜드보다 작업 흐름이 먼저 보이도록 한다.

- Paper #f5f4ed, ink #1c342d, forest #244b3e, secondary #5b675f.
- System UI / Malgun Gothic. 제목 36px, 본문 15px, 보조 13px.
- Desktop: 300px controls + flexible preview. Mobile: controls above preview.
- 버튼 최소 높이 44px. 선택 상태·포커스·오류·처리 중·다운로드 불가 상태를 명시한다.
- 결과 전환에만 짧은 fade를 사용하며 reduced-motion을 존중한다.
