"""Generate source-attributed individual AI brief PDFs."""
from __future__ import annotations
import re
from datetime import timezone
from html import escape
from io import BytesIO
from ..models import ContentItem

def _plain(value: str) -> str:
    lines = []
    for line in (value or '').splitlines():
        line = line.strip()
        while line.startswith('#'):
            line = line[1:].lstrip()
        if line.startswith(('- ', '* ', '+ ')):
            line = '• ' + line[2:]
        line = line.replace('**', '').replace('`', '').replace('*', '')
        lines.append(line)
    return '\n'.join(lines).strip()

def _p(value: str, style):
    from reportlab.platypus import Paragraph
    return Paragraph(escape(_plain(value)).replace('\\n','<br/>') or '—', style)

def render_item_pdf(item: ContentItem, language: str='zh') -> bytes:
    try:
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_LEFT
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.cidfonts import UnicodeCIDFont
        from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    except ImportError as exc:
        raise RuntimeError("PDF delivery requires the optional ReportLab package; install it with `pip install 'reportlab>=4.2.0'`.") from exc

    pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
    base=getSampleStyleSheet()
    title=ParagraphStyle('HT',parent=base['Title'],fontName='STSong-Light',fontSize=17,leading=23,alignment=TA_LEFT,textColor=colors.HexColor('#17365D'))
    head=ParagraphStyle('HH',parent=base['Heading2'],fontName='STSong-Light',fontSize=11,leading=15,textColor=colors.HexColor('#17365D'),spaceBefore=10,spaceAfter=5)
    body=ParagraphStyle('HB',parent=base['BodyText'],fontName='STSong-Light',fontSize=9.5,leading=15,wordWrap='CJK',spaceAfter=5)
    small=ParagraphStyle('HS',parent=body,fontSize=8,leading=12,textColor=colors.HexColor('#555555'))
    artifact=item.processing.artifacts.get(language) if item.processing else None
    analysis=item.processing.analysis if item.processing else None
    story=[_p('HORIZON · 汽车 AI 与整车控制情报简报',small),Spacer(1,3*mm),_p(artifact.title if artifact else item.title,title),HRFlowable(width='100%',thickness=.8,color=colors.HexColor('#9FBAD0')),Spacer(1,3*mm)]
    published=item.published_at.astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    rows=[('来源类型',item.source_type.value),('作者 / 来源',str(item.author or item.metadata.get('feed_name') or '未提供')),('发布时间',published),('原文链接',str(item.url)),('AI 重要性评分',f'{analysis.score}/10' if analysis and analysis.score is not None else '未评分')]
    table=Table([[_p(k,small),_p(v,small)] for k,v in rows],colWidths=[30*mm,145*mm])
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(0,-1),colors.HexColor('#EEF3F7')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.25,colors.HexColor('#D6DEE5')),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    story.extend([table,Spacer(1,4*mm)])
    if analysis and analysis.summary.strip(): story.extend([Paragraph('AI 摘要',head),_p(analysis.summary,body)])
    if analysis and analysis.reason.strip(): story.extend([Paragraph('AI 评价依据',head),_p(analysis.reason,body)])
    if artifact:
        for block in artifact.blocks: story.extend([Paragraph(escape(block.title),head),_p(block.content,body)])
        if artifact.sources:
            story.append(Paragraph('补充参考来源',head))
            for source in artifact.sources: story.append(_p(f'{source.title} — {source.url}',small))
    if analysis and analysis.tags: story.extend([Paragraph('主题标签',head),_p(' · '.join(analysis.tags),body)])
    story.extend([Spacer(1,5*mm),HRFlowable(width='100%',thickness=.5,color=colors.lightgrey),_p('说明：本文件由 Horizon 根据采集到的公开信息及 AI 分析生成，内容为摘要与技术解读，不包含原文全文。未明确提供的可信度或成熟度信息不作推断。',small)])
    output=BytesIO(); SimpleDocTemplate(output,pagesize=A4,rightMargin=17*mm,leftMargin=17*mm,topMargin=15*mm,bottomMargin=15*mm,title=(artifact.title if artifact else item.title)[:200],author='Horizon').build(story)
    return output.getvalue()

def safe_pdf_filename(item: ContentItem,index: int)->str:
    title=re.sub(r'[^\w-]+','_',item.title,flags=re.UNICODE).strip('_')
    return f'Horizon_{index:02d}_{(title or "brief")[:48]}.pdf'
