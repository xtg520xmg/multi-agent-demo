
from core.pipeline import run_pipeline

def test_pipeline():
    result = run_pipeline("写一个加法函数")
    assert "plan" in result
