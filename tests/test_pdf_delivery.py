from datetime import datetime, timezone
from src.models import ContentAnalysis, ContentArtifact, ContentBlock, ContentItem, ProcessingResult, ClassificationResult, SourceType
from src.services.pdf_report import render_item_pdf, safe_pdf_filename
from src.services.feishu_app import FeishuAppBotNotifier

def item():
    return ContentItem(id='rss:test:1',source_type=SourceType.RSS,title='AI vehicle control',url='https://example.com/article',published_at=datetime(2026,12,29,tzinfo=timezone.utc),content='source full text must not be copied',processing=ProcessingResult(classification=ClassificationResult(profile='vehicle-control',method='ai_match'),analysis=ContentAnalysis(score=8.5,reason='技术贡献明确',summary='一段中文摘要',tags=['RL']),artifacts={'zh':ContentArtifact(language='zh',title='人工智能车辆控制',blocks=[ContentBlock(id='technical',title='技术解读',content='采用强化学习进行控制优化。',primary=True)])}))

def test_pdf_is_valid_and_does_not_embed_source_full_text():
    result=render_item_pdf(item(),'zh')
    assert result.startswith(b'%PDF-') and len(result)>1000
    assert b'source full text must not be copied' not in result

def test_pdf_filename_is_safe():
    name=safe_pdf_filename(item(),2)
    assert name.startswith('Horizon_02_') and name.endswith('.pdf') and '/' not in name

def test_feishu_pdf_delivery_is_disabled_by_default(monkeypatch):
    monkeypatch.setenv('FEISHU_APP_ID','app')
    monkeypatch.setenv('FEISHU_APP_SECRET','secret')
    monkeypatch.setenv('FEISHU_CHAT_ID','chat')
    monkeypatch.delenv('FEISHU_PDF_ENABLED',raising=False)
    assert FeishuAppBotNotifier.from_env() is None

def test_feishu_notifier_requires_chat_id_when_enabled(monkeypatch):
    monkeypatch.setenv('FEISHU_PDF_ENABLED','true')
    monkeypatch.setenv('FEISHU_APP_ID','app')
    monkeypatch.setenv('FEISHU_APP_SECRET','secret')
    monkeypatch.delenv('FEISHU_CHAT_ID',raising=False)
    assert FeishuAppBotNotifier.from_env() is None


def test_pdf_can_render_first_pass_analysis_without_enrichment():
    candidate = item()
    candidate.processing.artifacts.clear()

    result = render_item_pdf(candidate, "zh")

    assert result.startswith(b"%PDF-")
    assert len(result) > 1000
