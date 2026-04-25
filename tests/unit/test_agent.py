import pytest
from src.core.agent import AIAgent
from src.models.schema import QueryRequest

@pytest.mark.asyncio
async def test_agent_response():
    agent = AIAgent()
    request = QueryRequest(query="What is the meaning of life?")
    response = await agent.process_query(request)
    
    assert response.answer is not None
    assert "meaning of life" in response.answer
    assert response.tokens_used > 0
