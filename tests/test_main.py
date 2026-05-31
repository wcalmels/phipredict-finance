"""
Tests for ΦPredict Finance
"""

import pytest
from phipredict_finance import PhiPredictFinance


@pytest.fixture
def system():
    """Create system instance for tests"""
    return PhiPredictFinance()


def test_initialization(system):
    """Test system initialization"""
    assert system.version == "1.5.0"
    assert system.status == "Production Ready"


def test_process(system):
    """Test process function"""
    result = system.process({"test": "input"})
    
    assert result["status"] == "success"
    assert result["project"] == "ΦPredict Finance"
    assert result["version"] == "1.5.0"


def test_info(system):
    """Test get_info function"""
    info = system.get_info()
    
    assert info["name"] == "ΦPredict Finance"
    assert info["version"] == "1.5.0"
    assert info["type"] == "fintech"


@pytest.mark.asyncio
async def test_async_process(system):
    """Test async process"""
    result = await system.process_async({"test": "async"})
    assert result["status"] == "success"
