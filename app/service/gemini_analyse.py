import json
from service.prompt import CONTRACT_ANALYSIS_PROMPT
from models import AnalysisResult, ClauseAnalysis, RiskFlag, RiskLevel
from pydantic import BaseModel
from config import GEMINI_API_KEY
from google import genai


client = genai.Client(api_key=GEMINI_API_KEY)

# async def analyze_contract(contract_id: str, text_content: str):
#     prompt = CONTRACT_ANALYSIS_PROMPT.format(contract_text=text_content[:15000])

#     interaction = client.interactions.create(
#         model="gemini-3.5-flash",
#         input=prompt
#     )

#     response_text = interaction.output_text
#     print("Raw response from Gemini API:", response_text)

#     if isinstance(response_text, str):
#         try:
#             data = json.loads(response_text)
#         except json.JSONDecodeError:
#             data = response_text
#     else:
#         data = response_text

#     if isinstance(data, dict) and "candidates" in data:
#         raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
#     elif isinstance(data, dict):
#         raw_text = json.dumps(data)
#     else:
#         raw_text = str(data)

#     raw_text = raw_text.strip()

#     if raw_text.startswith("```json"):
#         raw_text = raw_text[7:]
#     if raw_text.startswith("```"):
#         raw_text = raw_text[3:]
#     if raw_text.endswith("```"):
#         raw_text = raw_text[:-3]
#     raw_text = raw_text.strip()

#     analysis_data = json.loads(raw_text)

#     key_clauses = [
#         ClauseAnalysis(**clause)
#         for clause in analysis_data.get("key_clauses", [])
#     ]

#     risk_flags = [
#         RiskFlag(**risk)
#         for risk in analysis_data.get("risk_flags", [])
#     ]

#     result = AnalysisResult(
#         contract_id=contract_id,
#         summary=analysis_data.get("summary", ""),
#         contract_type=analysis_data.get("contract_type", "Unknown"),
#         key_clauses=key_clauses,
#         risk_flags=risk_flags,
#         overall_risk_level=analysis_data.get("overall_risk_level", "low"),
#         recommendations=analysis_data.get("recommendations", []),
#     )
#     return result

# Schema sent to Gemini (excludes file metadata we already know)
class GeminiContractSchema(BaseModel):
    summary: str
    contract_type: str
    key_clauses: list[ClauseAnalysis]
    risk_flags: list[RiskFlag]
    overall_risk_level: RiskLevel
    recommendations: list[str]

async def analyze_contract(parsed_doc: dict, filename: str) -> AnalysisResult:
    prompt = CONTRACT_ANALYSIS_PROMPT.format(contract_text=parsed_doc["text"][:100000])

    response = await client.aio.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": GeminiContractSchema,
        },
    )

    ai_data: GeminiContractSchema = response.parsed

    return AnalysisResult(
        filename=filename,
        page_count=parsed_doc["page_count"],
        word_count=parsed_doc["word_count"],
        **ai_data.model_dump()
    )