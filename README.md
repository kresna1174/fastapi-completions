# Boocamp FastAPI

FastAPI project for generating AI-powered text completions using OpenRouter.

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Create `.env` file:
```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

3. Run the server:
```bash
uv run uvicorn app.main:app --reload
```

## API Endpoints

### POST `/completions`

Generate AI text completions.

**Request:**
```json
{
  "message": "your prompt here",
  "lang": "id"
}
```

**Response:**
```json
{
  "data": "AI generated response..."
}
```

## Documentation

- Swagger UI: `http://localhost:8000/docs`
- Scalar API: `http://localhost:8000/scalar`
