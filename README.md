# Job RAG Portfolio

채용 공고 문서를 업로드하면 핵심 요구 역량, 주요 기술 스택, 포트폴리오 강조 포인트를 질문할 수 있는 경량 RAG 프로젝트입니다.

## MVP 범위

- PDF/TXT 채용 공고 업로드
- 텍스트 추출 및 정제
- Chunk 분할
- 임베딩 생성 및 저장
- 문서 기반 질문 응답

## 프로젝트 구조

```text
job-rag-portfolio/
├─ app/
├─ data/
├─ sample_data/
├─ tests/
├─ .env.example
├─ README.md
└─ requirements.txt
```

## 시작 전에 확인할 것

이 프로젝트는 Windows PowerShell 기준으로 가장 쉽게 실행할 수 있습니다.

먼저 아래 명령이 되는지 확인하세요.

```powershell
python --version
pip --version
```

만약 `python` 명령이 안 되면 Python이 설치되지 않았거나 PATH가 잡히지 않은 상태입니다.

이 경우:

1. Python 3.11 또는 3.12를 설치합니다.
2. 설치 중 `Add Python to PATH`를 반드시 체크합니다.
3. PowerShell을 완전히 닫았다가 다시 엽니다.
4. 다시 `python --version`을 확인합니다.

## 1. 프로젝트 실행 방법

### 1-1. 프로젝트 폴더로 이동

```powershell
cd "C:\Users\heuks\Desktop\취업공고_rag"
```

### 1-2. 가상환경 생성

```powershell
python -m venv .venv
```

### 1-3. 가상환경 활성화

```powershell
.\.venv\Scripts\Activate.ps1
```

정상적으로 활성화되면 PowerShell 앞에 `(.venv)`가 붙습니다.

예시:

```powershell
(.venv) PS C:\Users\heuks\Desktop\취업공고_rag>
```

### 1-4. PowerShell 실행 정책 오류가 날 때

`Activate.ps1` 실행이 막히면 아래 명령을 먼저 한 번 실행하세요.

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

그 다음 다시:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 1-5. 라이브러리 설치

```powershell
pip install -r requirements.txt
```

### 1-6. 환경변수 파일 생성

```powershell
Copy-Item .env.example .env
```

### 1-7. 서버 실행

```powershell
uvicorn app.main:app --reload
```

정상 실행되면 아래와 비슷한 로그가 보입니다.

```text
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

브라우저에서 아래 주소로 접속하세요.

- [http://127.0.0.1:8000](http://127.0.0.1:8000)
- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

참고:

- `GET / HTTP/1.1 200 OK` 는 정상입니다.
- `GET /favicon.ico 404 Not Found` 도 무시해도 됩니다.
  브라우저 탭 아이콘 파일이 없어서 나는 일반적인 메시지입니다.

## 2. 처음 실행해보는 사람용 빠른 테스트 가이드

이 프로젝트는 Swagger 문서에서 바로 테스트할 수 있습니다.

테스트는 아래 순서로 진행하세요.

1. 서버 실행
2. `/docs` 접속
3. `POST /api/upload` 실행
4. 응답에서 `document_id` 복사
5. `POST /api/query` 실행

### 2-1. 샘플 데이터 위치

바로 테스트할 수 있도록 샘플 파일을 넣어두었습니다.

- [sample_data/(채용공고문) 2025년도 계약직 채용.pdf](sample_data\(채용공고문) 2025년도 계약직 채용.pdf)

이 파일을 먼저 업로드해서 테스트하면 됩니다.

### 2-2. 업로드 API 테스트

Swagger 문서에서 `POST /api/upload`를 찾습니다.

1. `Try it out` 클릭
2. `Choose File` 클릭
3. `sample_data/(채용공고문) 2025년도 계약직 채용.pdf` 선택
4. `Execute` 클릭

정상 응답 예시:

```json
{
  "document_id": "a1b2c3d4e5f6",
  "filename": "(채용공고문) 2025년도 계약직 채용.pdf",
  "content_type": "text/plain",
  "chunk_count": 2,
  "preview": "..."
}
```

여기서 가장 중요한 값은 `document_id` 입니다.

이 값을 복사해서 다음 단계에서 사용해야 합니다.

### 2-3. query에서 자주 하는 실수

아래처럼 설명 문구를 그대로 넣으면 안 됩니다.

```json
{
  "question": "이 공고의 핵심 요구 역량 5개만 뽑아줘",
  "document_id": "방금_업로드에서_받은_document_id",
  "top_k": 4
}
```

위 값은 예시 문구라서 실제 문서 ID가 아닙니다.

반드시 upload 응답에서 받은 실제 값을 넣어야 합니다.

예:

```json
{
  "question": "이 공고의 핵심 요구 역량 5개만 뽑아줘",
  "document_id": "a1b2c3d4e5f6",
  "top_k": 4
}
```

### 2-4. query API 테스트

Swagger 문서에서 `POST /api/query`를 찾습니다.

1. `Try it out` 클릭
2. 아래 예시처럼 JSON 입력
3. `document_id`를 실제 upload 응답값으로 변경
4. `Execute` 클릭

예시 요청:

```json
{
  "question": "이 공고의 핵심 요구 역량 5개만 뽑아줘",
  "document_id": "a1b2c3d4e5f6",
  "top_k": 4
}
```

정상 응답 예시:

```json
{
  "document_id": "a1b2c3d4e5f6",
  "question": "이 공고의 핵심 요구 역량 5개만 뽑아줘",
  "answer": "...",
  "evidence": [
    "...",
    "..."
  ]
}
```

### 2-5. 추천 질문 예시

아래 질문들로 먼저 테스트해보는 것을 추천합니다.

```json
{
  "question": "이 공고의 핵심 요구 역량 5개만 뽑아줘",
  "document_id": "실제_document_id",
  "top_k": 4
}
```

```json
{
  "question": "이 공고의 주요 기술 스택을 요약해줘",
  "document_id": "실제_document_id",
  "top_k": 4
}
```

```json
{
  "question": "이 공고에 맞춰 포트폴리오에서 무엇을 강조해야 해?",
  "document_id": "실제_document_id",
  "top_k": 4
}
```

## 3. sample_data로 확인할 수 있는 흐름

`sample_job_posting.txt`를 업로드하면 아래 흐름을 한 번에 확인할 수 있습니다.

1. 파일 업로드
2. 텍스트 정제
3. 청크 분할
4. 임베딩 생성
5. 저장된 문서 검색
6. 질문 기반 답변 생성

즉, 이 샘플 하나만으로도 MVP 전체 흐름을 검증할 수 있습니다.

## 4. 자주 만나는 문제

### 4-1. `python` 명령이 안 됩니다

원인:

- Python이 설치되지 않았음
- PATH 설정이 안 됨

해결:

1. Python 설치
2. `Add Python to PATH` 체크
3. PowerShell 재실행

### 4-2. `Activate.ps1` 실행이 막힙니다

아래 명령 실행 후 다시 활성화합니다.

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 4-3. `/api/query`에서 404가 납니다

원인:

- 실제 `document_id` 대신 예시 문구를 넣은 경우가 가장 많습니다.

에러 예시:

```json
{
  "detail": "Document index not found for '방금_업로드에서_받은_document_id'."
}
```

해결:

- upload 응답에서 받은 실제 `document_id`를 넣으세요.

### 4-4. PDF 업로드는 되는데 답변이 이상합니다

가능한 원인:

- PDF 텍스트 추출 품질이 낮음
- 원본 PDF가 이미지 기반 PDF임

해결:

- 먼저 TXT 샘플 파일로 정상 동작 확인
- 그 다음 실제 PDF로 테스트

### 4-5. OpenAI 키가 없어도 되나요

네, 됩니다.

현재 구현은:

- `OPENAI_API_KEY`가 있으면 OpenAI 임베딩과 응답 생성 사용
- 키가 없으면 로컬 fallback 방식 사용

즉, 처음 구조 테스트는 키 없이도 가능합니다.

## 5. 주요 API

- `POST /api/upload`
- `POST /api/query`

## 6. 현재 구현 메모

- `OPENAI_API_KEY`가 있으면 OpenAI 임베딩과 응답 생성을 사용합니다.
- 키가 없으면 로컬 해시 기반 임베딩과 간단한 fallback 응답으로 동작합니다.
- 벡터 저장은 MVP 단계라 문서별 JSON 인덱스로 단순화했습니다.
