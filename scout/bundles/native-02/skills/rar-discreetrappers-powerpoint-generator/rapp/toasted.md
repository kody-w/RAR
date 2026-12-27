---
name: "rar-discreetrappers-powerpoint-generator"
description: "Generate professional PowerPoint presentations using Microsoft templates.\n\nTemplates available:\n- BaseTemplateBlue: Microsoft corporate template (recommended)\n- ZavaTemplate: Modern business template\n- BaseTemplateDynamics: Dynamics-style template\n\nActions:\n- create_presentation: Create multi-slide presentation\n- list_templates: List available templates and their layouts\n- list_layouts: List layouts for a specific template\n\nSlide types: title, section, content, two_column, comparison, quote, stats, pipeline, blank\n\nExample:\n{\n  \"action\": \"create_presentation\",\n  \"customer\": \"Contoso\",\n  \"template\": \"BaseTemplateBlue\",\n  \"output_filename\": \"my_presentation\",\n  \"slides\": [\n    {\"type\": \"title\", \"title\": \"My Presentation\", \"subtitle\": \"Subtitle here\"},\n    {\"type\": \"content\", \"title\": \"Key Points\", \"bullets\": [\"Point 1\", \"Point 2\"]},\n    {\"type\": \"comparison\", \"title\": \"Before vs After\", \"left_label\": \"Before\", \"right_label\": \"After\", \"left_items\": [\"Old way\"], \"right_items\": [\"New way\"]}\n  ]\n}"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/powerpoint_generator_agent", "rar_sha256": "e1c71838845673ea756b0fea8afa04d3c9014964423cdaf354547df96af9a7e6", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Bill Whalen", "tags": ["productivity", "powerpoint", "presentations", "templates", "microsoft"]}
---

PowerPoint Generator Agent V2 - Template-Based Microsoft Design
Purpose: Generate professional PowerPoint presentations using Microsoft templates

Design principles:
- Template-based generation for consistent branding
- Supports multiple templates (BaseTemplateBlue, ZavaTemplate, etc.)
- Smart layout selection based on content type
- Proper placeholder population
- Fallback to programmatic generation if template not available

Templates supported:
- BaseTemplateBlue.pptx: Microsoft corporate template (113 layouts)
- ZavaTemplate.pptx: Modern business template (62 layouts)
- BaseTemplateDynamics.pptx: Dynamics-style template

Usage:
1. With template: action="create_presentation", template="BaseTemplateBlue", slides=[...]
2. Without template: action="create_presentation", slides=[...] (uses default styling)

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "create_presentation",
        "list_templates",
        "list_layouts"
      ],
      "type": "string"
    },
    "customer": {
      "description": "Customer name - creates a subfolder in docs/ppt for this customer",
      "type": "string"
    },
    "output_filename": {
      "type": "string"
    },
    "slides": {
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "template": {
      "description": "Template name (BaseTemplateBlue, ZavaTemplate, BaseTemplateDynamics)",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `powerpoint_generator_agent.py` and embedded as the fenced Python below (sha256 e1c71838845673ea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `powerpoint_generator_agent.py` first:

```bash
python3 powerpoint_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 powerpoint_generator_agent.py   # or on stdin
python3 powerpoint_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/powerpoint_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/powerpoint_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/powerpoint_generator_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PowerPoint Generator Agent V2 - Template-Based Microsoft Design
Purpose: Generate professional PowerPoint presentations using Microsoft templates

Design principles:
- Template-based generation for consistent branding
- Supports multiple templates (BaseTemplateBlue, ZavaTemplate, etc.)
- Smart layout selection based on content type
- Proper placeholder population
- Fallback to programmatic generation if template not available

Templates supported:
- BaseTemplateBlue.pptx: Microsoft corporate template (113 layouts)
- ZavaTemplate.pptx: Modern business template (62 layouts)
- BaseTemplateDynamics.pptx: Dynamics-style template

Usage:
1. With template: action="create_presentation", template="BaseTemplateBlue", slides=[...]
2. Without template: action="create_presentation", slides=[...] (uses default styling)
"""

from __future__ import annotations

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/powerpoint_generator_agent",
    "version": "1.0.2",
    "display_name": "PowerPointGeneratorV2",
    "description": "Generates PowerPoint decks from slide specs with python-pptx, using Microsoft templates and smart layout selection.",
    "author": "Bill Whalen",
    "tags": ["productivity", "powerpoint", "presentations", "templates", "microsoft"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import logging
import os
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

# Import python-pptx
try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
    from pptx.oxml.ns import nsmap
    PPTX_AVAILABLE = True
except ImportError as e:
    PPTX_AVAILABLE = False
    PPTX_IMPORT_ERROR = str(e)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PowerPointGeneratorAgentV2(BasicAgent):
    """
    Agent for generating professional presentations using Microsoft templates.
    """

    # Template configurations - maps template names to layout indexes
    TEMPLATE_CONFIGS = {
        "PowerpointTemplateBlue": {
            "file": "docs/ppt/ppt_templates/PowerpointTemplateBlue.pptx",
            "layouts": {
                "title": 2,  # "Title Slide"
                "title_photo": 0,  # "Title square photo"
                "section": 102,  # "Section Divider"
                "content": 9,  # "Title and Content"
                "two_column": 11,  # "Two Column Bullet text"
                "three_column": 15,  # "Three Column Bullet with Subtitles"
                "four_column": 16,  # "Four Column Bullet with Subtitles"
                "comparison": 11,  # "Two Column Bullet text"
                "quote": 64,  # "Quote slide 1b"
                "code": 94,  # "Developer Code Layout full page"
                "demo": 100,  # "Demo slide"
                "blank": 108,  # "Blank 12 Column"
                "closing": 111,  # "Closing logo slide"
                "title_only": 18,  # "Title Only"
            }
        },
        "BaseTemplateBlueV2": {
            "file": "docs/ppt/BaseTemplateBlueV2.pptx",
            "layouts": {
                "title": 2,  # "Title Slide"
                "title_photo": 0,  # "Title square photo"
                "section": 102,  # "Section Divider"
                "content": 9,  # "Title and Content"
                "two_column": 11,  # "Two Column Bullet text"
                "three_column": 15,  # "Three Column Bullet with Subtitles"
                "four_column": 16,  # "Four Column Bullet with Subtitles"
                "comparison": 11,  # "Two Column Bullet text"
                "quote": 64,  # "Quote slide 1b"
                "code": 94,  # "Developer Code Layout full page"
                "demo": 100,  # "Demo slide"
                "blank": 108,  # "Blank 12 Column"
                "closing": 111,  # "Closing logo slide"
                "title_only": 18,  # "Title Only"
            }
        },
        "BaseTemplateBlue": {
            "file": "docs/ppt/BaseTemplateBlue.pptx",
            "layouts": {
                "title": 2,  # "Title Slide"
                "title_photo": 0,  # "Title square photo"
                "section": 102,  # "Section Divider"
                "content": 9,  # "Title and Content"
                "two_column": 11,  # "Two Column Bullet text"
                "three_column": 15,  # "Three Column Bullet with Subtitles"
                "four_column": 16,  # "Four Column Bullet with Subtitles"
                "comparison": 11,  # "Two Column Bullet text"
                "quote": 64,  # "Quote slide 1b"
                "code": 94,  # "Developer Code Layout full page"
                "demo": 100,  # "Demo slide"
                "blank": 108,  # "Blank 12 Column"
                "closing": 111,  # "Closing logo slide"
                "title_only": 18,  # "Title Only"
            }
        },
        "ZavaTemplate": {
            "file": "docs/ppt/ZavaTemplate.pptx",
            "layouts": {
                "title": 0,  # "Title 1"
                "title_photo": 10,  # "Title Photo 1"
                "section": 14,  # "Section Header 1"
                "content": 24,  # "Content 1"
                "two_column": 41,  # "Two Content"
                "comparison": 43,  # "Comparison"
                "quote": 59,  # "Quote"
                "statement": 56,  # "Statement"
                "number": 53,  # "Number Large"
                "conclusion": 48,  # "Conclusion 1"
                "blank": 45,  # "Blank"
                "title_only": 44,  # "Title Only"
                "agenda": 20,  # "Agenda"
            }
        },
        "BaseTemplateDynamics": {
            "file": "docs/ppt/BaseTemplateDynamics.pptx",
            "layouts": {
                "title": 0,
                "content": 1,
                "blank": 6,
            }
        }
    }

    # Microsoft color palette
    COLORS = {
        "ms_blue": "0078D4",
        "ms_dark_blue": "004578",
        "ms_light_blue": "50E6FF",
        "ms_green": "107C10",
        "ms_red": "D13438",
        "ms_orange": "FF8C00",
        "ms_purple": "5C2D91",
        "black": "000000",
        "dark_gray": "323130",
        "medium_gray": "605E5C",
        "light_gray": "A19F9D",
        "white": "FFFFFF",
    }

    # Segoe UI fonts (Microsoft standard)
    FONTS = {
        "title": {"name": "Segoe UI Semibold", "size": 44, "bold": False},
        "subtitle": {"name": "Segoe UI", "size": 24, "bold": False},
        "heading": {"name": "Segoe UI Semibold", "size": 28, "bold": False},
        "body": {"name": "Segoe UI", "size": 18, "bold": False},
        "caption": {"name": "Segoe UI", "size": 14, "bold": False},
    }

    def __init__(self):
        self.name = 'PowerPointGeneratorV2'
        self.metadata = {
            "name": self.name,
            "description": """Generate professional PowerPoint presentations using Microsoft templates.

Templates available:
- BaseTemplateBlue: Microsoft corporate template (recommended)
- ZavaTemplate: Modern business template
- BaseTemplateDynamics: Dynamics-style template

Actions:
- create_presentation: Create multi-slide presentation
- list_templates: List available templates and their layouts
- list_layouts: List layouts for a specific template

Slide types: title, section, content, two_column, comparison, quote, stats, pipeline, blank

Example:
{
  "action": "create_presentation",
  "customer": "Contoso",
  "template": "BaseTemplateBlue",
  "output_filename": "my_presentation",
  "slides": [
    {"type": "title", "title": "My Presentation", "subtitle": "Subtitle here"},
    {"type": "content", "title": "Key Points", "bullets": ["Point 1", "Point 2"]},
    {"type": "comparison", "title": "Before vs After", "left_label": "Before", "right_label": "After", "left_items": ["Old way"], "right_items": ["New way"]}
  ]
}""",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["create_presentation", "list_templates", "list_layouts"]
                    },
                    "customer": {
                        "type": "string",
                        "description": "Customer name - creates a subfolder in docs/ppt for this customer"
                    },
                    "template": {
                        "type": "string",
                        "description": "Template name (BaseTemplateBlue, ZavaTemplate, BaseTemplateDynamics)"
                    },
                    "slides": {
                        "type": "array",
                        "items": {"type": "object"}
                    },
                    "output_filename": {"type": "string"},
                },
                "required": ["action"]
            }
        }
        super().__init__(self.name, self.metadata)

        try:
            self.storage = get_storage_manager()
        except Exception as e:
            logger.warning(f"Storage not available: {e}")
            self.storage = None

        # Find base path for templates
        self.base_path = self._find_base_path()

    def _find_base_path(self) -> str:
        """Find the base path for the RAPP project."""
        # Try common locations
        possible_paths = [
            os.getcwd(),
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "c:/Users/billwhalen/OneDrive - Microsoft/Documents/GitHub/RAPP/CommunityRAPP-main",
        ]
        for path in possible_paths:
            if os.path.exists(os.path.join(path, "docs", "ppt")):
                return path
        return os.getcwd()

    def perform(self, **kwargs) -> str:
        """Execute the requested action."""
        if not PPTX_AVAILABLE:
            return json.dumps({
                "status": "error",
                "error": f"python-pptx library not available: {PPTX_IMPORT_ERROR}",
                "suggestion": "Install with: pip install python-pptx"
            })

        action = kwargs.get('action', 'create_presentation')

        try:
            if action == 'list_templates':
                return self._list_templates()
            elif action == 'list_layouts':
                return self._list_layouts(kwargs.get('template', 'BaseTemplateBlue'))
            elif action == 'create_presentation':
                return self._create_presentation(**kwargs)
            else:
                return json.dumps({
                    "status": "error",
                    "error": f"Unknown action: {action}",
                    "available_actions": ["create_presentation", "list_templates", "list_layouts"]
                })
        except Exception as e:
            logger.error(f"PowerPoint generation error: {e}")
            import traceback
            return json.dumps({
                "status": "error",
                "error": str(e),
                "traceback": traceback.format_exc()
            })

    def _list_templates(self) -> str:
        """List available templates."""
        templates = {}
        for name, config in self.TEMPLATE_CONFIGS.items():
            # Normalize path separators for Windows
            template_rel_path = config["file"].replace("/", os.sep)
            template_path = os.path.join(self.base_path, template_rel_path)
            templates[name] = {
                "file": config["file"],
                "exists": os.path.exists(template_path),
                "layouts": list(config["layouts"].keys())
            }
        return json.dumps({"status": "success", "templates": templates}, indent=2)

    def _list_layouts(self, template_name: str) -> str:
        """List layouts for a specific template."""
        if template_name not in self.TEMPLATE_CONFIGS:
            return json.dumps({
                "status": "error",
                "error": f"Unknown template: {template_name}",
                "available": list(self.TEMPLATE_CONFIGS.keys())
            })

        config = self.TEMPLATE_CONFIGS[template_name]
        # Normalize path separators for Windows
        template_rel_path = config["file"].replace("/", os.sep)
        template_path = os.path.join(self.base_path, template_rel_path)

        if not os.path.exists(template_path):
            return json.dumps({
                "status": "error",
                "error": f"Template file not found: {template_path}"
            })

        # Handle .potx files by converting to .pptx in temp location
        import tempfile
        import shutil
        
        actual_path = template_path
        if template_path.lower().endswith('.potx'):
            temp_dir = tempfile.gettempdir()
            temp_pptx = os.path.join(temp_dir, f"temp_template_{template_name}.pptx")
            shutil.copy2(template_path, temp_pptx)
            actual_path = temp_pptx

        prs = Presentation(actual_path)
        layouts = []
        for i, layout in enumerate(prs.slide_layouts):
            layouts.append({"index": i, "name": layout.name})

        return json.dumps({
            "status": "success",
            "template": template_name,
            "layout_count": len(layouts),
            "mapped_layouts": config["layouts"],
            "all_layouts": layouts
        }, indent=2)

    def _hex_to_rgb(self, hex_color: str) -> RGBColor:
        """Convert hex color to RGBColor."""
        hex_color = hex_color.lstrip('#')
        return RGBColor(
            int(hex_color[0:2], 16),
            int(hex_color[2:4], 16),
            int(hex_color[4:6], 16)
        )

    def _create_presentation(self, **kwargs) -> str:
        """Create a presentation using templates."""
        template_name = kwargs.get('template', 'BaseTemplateBlue')
        slides = kwargs.get('slides', [])
        output_filename = kwargs.get('output_filename', 'presentation')

        if not slides:
            return json.dumps({
                "status": "error",
                "error": "No slides provided. Use 'slides' parameter with array of slide configs."
            })

        # Load template or create blank presentation
        prs = self._load_template(template_name)
        if prs is None:
            return json.dumps({
                "status": "error",
                "error": f"Could not load template: {template_name}"
            })

        config = self.TEMPLATE_CONFIGS.get(template_name, {})
        layout_map = config.get("layouts", {})

        # Process each slide
        for i, slide_config in enumerate(slides):
            slide_type = slide_config.get('type', 'content')
            self._add_slide(prs, slide_config, slide_type, layout_map, i + 1)

        return self._save_presentation(prs, output_filename, kwargs)

    def _remove_placeholder_shapes(self, slide) -> None:
        """Remove placeholder shapes from a slide to avoid template artifacts."""
        shapes_to_remove = []
        for shape in slide.shapes:
            # Check if it's a placeholder shape
            if hasattr(shape, 'placeholder_format') and shape.placeholder_format is not None:
                shapes_to_remove.append(shape)
        
        # Remove the placeholder shapes
        for shape in shapes_to_remove:
            sp = shape._element
            sp.getparent().remove(sp)

    def _load_template(self, template_name: str) -> Optional[Presentation]:
        """Load a PowerPoint template."""
        if template_name not in self.TEMPLATE_CONFIGS:
            logger.warning(f"Unknown template {template_name}, using blank presentation")
            prs = Presentation()
            prs.slide_width = Inches(13.333)
            prs.slide_height = Inches(7.5)
            return prs

        config = self.TEMPLATE_CONFIGS[template_name]
        # Normalize path separators for Windows
        template_rel_path = config["file"].replace("/", os.sep)
        template_path = os.path.join(self.base_path, template_rel_path)

        if not os.path.exists(template_path):
            logger.warning(f"Template file not found: {template_path}")
            prs = Presentation()
            prs.slide_width = Inches(13.333)
            prs.slide_height = Inches(7.5)
            return prs

        try:
            # Handle .potx files by converting to .pptx in temp location
            import tempfile
            import shutil
            
            if template_path.lower().endswith('.potx'):
                # Copy .potx to temp .pptx file (python-pptx doesn't support .potx directly)
                temp_dir = tempfile.gettempdir()
                temp_pptx = os.path.join(temp_dir, f"temp_template_{template_name}.pptx")
                shutil.copy2(template_path, temp_pptx)
                template_path = temp_pptx
            
            prs = Presentation(template_path)
            # Remove any existing slides from template
            while len(prs.slides) > 0:
                rId = prs.slides._sldIdLst[0].rId
                prs.part.drop_rel(rId)
                del prs.slides._sldIdLst[0]
            return prs
        except Exception as e:
            logger.error(f"Error loading template: {e}")
            return None

    def _add_slide(self, prs: Presentation, config: Dict, slide_type: str, 
                   layout_map: Dict, page_num: int) -> None:
        """Add a slide based on type and configuration."""
        # Get the appropriate layout
        layout_idx = layout_map.get(slide_type, layout_map.get('content', 0))

        # Ensure layout index is valid
        if layout_idx >= len(prs.slide_layouts):
            layout_idx = 0

        layout = prs.slide_layouts[layout_idx]
        slide = prs.slides.add_slide(layout)

        # Populate the slide based on type
        if slide_type == 'title':
            self._populate_title_slide(slide, config)
        elif slide_type == 'section':
            self._populate_section_slide(slide, config)
        elif slide_type == 'content':
            self._populate_content_slide(slide, config)
        elif slide_type in ['two_column', 'comparison']:
            self._populate_comparison_slide(slide, config)
        elif slide_type == 'quote':
            self._populate_quote_slide(slide, config)
        elif slide_type == 'stats':
            self._populate_stats_slide(slide, prs, config)
        elif slide_type == 'pipeline':
            self._populate_pipeline_slide(slide, prs, config)
        elif slide_type == 'image':
            self._populate_image_slide(slide, config)
        elif slide_type == 'title_image':
            self._populate_title_image_slide(slide, config)
        elif slide_type == 'value_cards':
            self._populate_value_cards_slide(slide, config)
        elif slide_type == 'before_after':
            self._populate_before_after_slide(slide, config)
        elif slide_type == 'agent_cards':
            self._populate_agent_cards_slide(slide, config)
        elif slide_type == 'metric_boxes':
            self._populate_metric_boxes_slide(slide, config)
        elif slide_type == 'process_flow':
            self._populate_process_flow_slide(slide, config)
        else:
            # Default content slide
            self._populate_content_slide(slide, config)

    def _populate_image_slide(self, slide, config: Dict) -> None:
        """Populate a slide with an image."""
        title = config.get('title', '')
        image_path = config.get('image_path', '')
        caption = config.get('caption', '')
        
        # Remove non-title placeholders to avoid artifacts
        shapes_to_remove = []
        title_shape = None
        for shape in slide.shapes:
            if hasattr(shape, 'placeholder_format') and shape.placeholder_format is not None:
                if shape.placeholder_format.type == 1:  # Title placeholder
                    title_shape = shape
                else:
                    shapes_to_remove.append(shape)
        
        for shape in shapes_to_remove:
            sp = shape._element
            sp.getparent().remove(sp)
        
        # Set title
        if title_shape and title:
            title_shape.text_frame.paragraphs[0].text = title
            self._style_text(title_shape.text_frame.paragraphs[0], "heading")
        elif title:
            self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Add image if path exists
        if image_path and os.path.exists(image_path):
            # Calculate centered position
            img_width = Inches(10)
            img_left = Inches(1.667)  # Center on 13.333" wide slide
            img_top = Inches(1.3)
            img_height = Inches(5.5)
            
            slide.shapes.add_picture(image_path, img_left, img_top, width=img_width)
        
        # Add caption if provided
        if caption:
            caption_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.9), Inches(12.333), Inches(0.4))
            tf = caption_box.text_frame
            p = tf.paragraphs[0]
            p.text = caption
            p.font.size = Pt(12)
            p.font.italic = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
            p.alignment = PP_ALIGN.CENTER

    def _populate_title_image_slide(self, slide, config: Dict) -> None:
        """Populate a slide with title, content bullets, and an image side by side."""
        title = config.get('title', '')
        content = config.get('content', [])
        image_path = config.get('image_path', '')
        
        # Set title
        title_set = False
        for shape in slide.shapes:
            if shape.has_text_frame and shape.placeholder_format:
                if shape.placeholder_format.type == 1:
                    shape.text_frame.paragraphs[0].text = title
                    self._style_text(shape.text_frame.paragraphs[0], "heading")
                    title_set = True
                    break
        
        if not title_set and title:
            self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Add content on left side
        if content:
            self._add_bullet_textbox(slide, content, 0.5, 1.3, 5.5, 5.5)
        
        # Add image on right side
        if image_path and os.path.exists(image_path):
            img_left = Inches(6.5)
            img_top = Inches(1.3)
            img_width = Inches(6.3)
            slide.shapes.add_picture(image_path, img_left, img_top, width=img_width)

    def _populate_title_slide(self, slide, config: Dict) -> None:
        """Populate a title slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        subtitle = config.get('subtitle', '')

        # Title slides have dark background - use white text
        self._add_title_textbox(slide, title, 0.5, 2.5, 12.333, color="#FFFFFF")
        if subtitle:
            self._add_subtitle_textbox(slide, subtitle, 0.5, 3.5, 12.333, color="#CCCCCC")

    def _populate_section_slide(self, slide, config: Dict) -> None:
        """Populate a section divider slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')

        # Section slides have dark background - use white text
        self._add_title_textbox(slide, title, 0.5, 3.0, 12.333, size=36, color="#FFFFFF")

    def _populate_content_slide(self, slide, config: Dict) -> None:
        """Populate a content slide with bullets."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        bullets = config.get('bullets', config.get('content', []))

        # Add title and content as textboxes (placeholders removed)
        if title:
            self._add_title_textbox(slide, title, 0.5, 0.5, 12.333, size=28)
        if bullets:
            self._add_bullet_textbox(slide, bullets, 0.5, 1.5, 12.333, 5.5)

    def _populate_comparison_slide(self, slide, config: Dict) -> None:
        """Populate a comparison/two-column slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        
        # Support both old format (left_label/right_label) and new format (left/right objects)
        left_data = config.get('left', {})
        right_data = config.get('right', {})
        
        if isinstance(left_data, dict):
            # New format with nested title/content
            left_label = left_data.get('title', config.get('left_label', 'Left'))
            left_items = left_data.get('content', config.get('left_items', []))
        else:
            left_label = config.get('left_label', 'Before')
            left_items = config.get('left_items', [])
            
        if isinstance(right_data, dict):
            right_label = right_data.get('title', config.get('right_label', 'Right'))
            right_items = right_data.get('content', config.get('right_items', []))
        else:
            right_label = config.get('right_label', 'After')
            right_items = config.get('right_items', [])

        # Add title as textbox (placeholders removed)
        if title:
            self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)

        # Add comparison content via text boxes
        self._add_two_column_content(slide, left_label, right_label, left_items, right_items)

    def _populate_quote_slide(self, slide, config: Dict) -> None:
        """Populate a quote slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        quote = config.get('quote', '')
        author = config.get('author', config.get('quote_author', ''))

        # Add quote box directly (placeholders removed)
        self._add_quote_box(slide, quote, author)

    def _populate_stats_slide(self, slide, prs, config: Dict) -> None:
        """Populate a stats/metrics slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        stats = config.get('stats', config.get('metrics', []))

        # Add title as textbox (placeholders removed)
        if title:
            self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)

        # Add stats boxes
        self._add_stats_boxes(slide, prs, stats)

    def _populate_pipeline_slide(self, slide, prs, config: Dict) -> None:
        """Populate a pipeline/process slide."""
        # Remove all placeholder shapes to avoid template artifacts
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        steps = config.get('steps', [])

        # Add title as textbox (placeholders removed)
        if title:
            self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)

        # Add pipeline visualization
        self._add_pipeline_boxes(slide, prs, steps)

    def _populate_value_cards_slide(self, slide, config: Dict) -> None:
        """Populate a slide with value proposition cards (like the HTML demo)."""
        # Remove template placeholders first
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        cards = config.get('cards', [])
        
        # Set title
        self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Calculate card positions (up to 4 cards per row)
        num_cards = len(cards)
        card_width = 3.8
        card_height = 2.8
        gap = 0.3
        
        if num_cards <= 3:
            start_x = (13.333 - (num_cards * card_width + (num_cards - 1) * gap)) / 2
            cards_per_row = num_cards
        else:
            start_x = (13.333 - (3 * card_width + 2 * gap)) / 2
            cards_per_row = 3
        
        for i, card in enumerate(cards):
            row = i // cards_per_row
            col = i % cards_per_row
            x = start_x + col * (card_width + gap)
            y = 1.3 + row * (card_height + 0.3)
            
            self._add_value_card(slide, card, x, y, card_width, card_height)

    def _add_value_card(self, slide, card: Dict, x: float, y: float, 
                        width: float, height: float) -> None:
        """Add a single value card with icon, title, description, and before/after."""
        icon = card.get('icon', '📊')
        title = card.get('title', '')
        description = card.get('description', '')
        before = card.get('before', '')
        after = card.get('after', '')
        
        # Card background
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(y), Inches(width), Inches(height)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.line.color.rgb = self._hex_to_rgb(self.COLORS["light_gray"])
        shape.line.width = Pt(1)
        shape.shadow.inherit = False
        
        # Icon
        icon_box = slide.shapes.add_textbox(Inches(x), Inches(y + 0.15), Inches(width), Inches(0.5))
        tf = icon_box.text_frame
        p = tf.paragraphs[0]
        p.text = icon
        p.font.size = Pt(32)
        p.alignment = PP_ALIGN.CENTER
        
        # Title
        title_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.65), Inches(width - 0.2), Inches(0.4))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        p.alignment = PP_ALIGN.CENTER
        
        # Description
        if description:
            desc_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 1.05), Inches(width - 0.2), Inches(0.6))
            tf = desc_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = description
            p.font.size = Pt(10)
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
            p.alignment = PP_ALIGN.CENTER
        
        # Before/After if provided
        if before and after:
            ba_y = y + height - 0.6
            
            # Before (red, strikethrough)
            before_box = slide.shapes.add_textbox(Inches(x + 0.15), Inches(ba_y), Inches(1.2), Inches(0.35))
            tf = before_box.text_frame
            p = tf.paragraphs[0]
            p.text = before
            p.font.size = Pt(11)
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_red"])
            p.alignment = PP_ALIGN.CENTER
            
            # Arrow
            arrow_box = slide.shapes.add_textbox(Inches(x + 1.4), Inches(ba_y), Inches(0.6), Inches(0.35))
            tf = arrow_box.text_frame
            p = tf.paragraphs[0]
            p.text = "→"
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_green"])
            p.alignment = PP_ALIGN.CENTER
            
            # After (green)
            after_box = slide.shapes.add_textbox(Inches(x + 2.0), Inches(ba_y), Inches(1.5), Inches(0.35))
            tf = after_box.text_frame
            p = tf.paragraphs[0]
            p.text = after
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_green"])
            p.alignment = PP_ALIGN.CENTER

    def _populate_before_after_slide(self, slide, config: Dict) -> None:
        """Populate a slide showing before/after transformation."""
        # Remove template placeholders first
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        items = config.get('items', [])
        
        # Set title
        self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Create table-like layout with before/after
        y_start = 1.3
        row_height = 0.7
        
        # Headers
        self._add_ba_header(slide, "Challenge", 0.5, y_start, 4.5, "ms_red")
        self._add_ba_header(slide, "", 5.1, y_start, 1.0, "ms_green")  # Arrow column
        self._add_ba_header(slide, "Solution", 6.2, y_start, 6.5, "ms_green")
        
        for i, item in enumerate(items):
            row_y = y_start + 0.5 + (i * row_height)
            before = item.get('before', '')
            after = item.get('after', '')
            
            # Before text
            self._add_ba_item(slide, before, 0.5, row_y, 4.5, "dark_gray")
            
            # Arrow
            arrow = slide.shapes.add_textbox(Inches(5.1), Inches(row_y), Inches(1.0), Inches(0.5))
            tf = arrow.text_frame
            p = tf.paragraphs[0]
            p.text = "→"
            p.font.size = Pt(24)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_green"])
            p.alignment = PP_ALIGN.CENTER
            
            # After text
            self._add_ba_item(slide, after, 6.2, row_y, 6.5, "ms_green", bold=True)

    def _add_ba_header(self, slide, text: str, x: float, y: float, 
                       width: float, color: str) -> None:
        """Add a before/after header."""
        box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(0.45))
        tf = box.text_frame
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS[color])

    def _add_ba_item(self, slide, text: str, x: float, y: float, 
                     width: float, color: str, bold: bool = False) -> None:
        """Add a before/after item."""
        box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(0.5))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"• {text}"
        p.font.size = Pt(14)
        p.font.bold = bold
        p.font.color.rgb = self._hex_to_rgb(self.COLORS[color])

    def _populate_agent_cards_slide(self, slide, config: Dict) -> None:
        """Populate a slide with agent cards (colored boxes like HTML demo)."""
        # Remove template placeholders first
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        agents = config.get('agents', [])
        
        # Set title
        self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Layout agents in a grid
        num_agents = len(agents)
        cols = min(3, num_agents)
        card_width = 3.9
        card_height = 2.0
        gap = 0.2
        
        start_x = (13.333 - (cols * card_width + (cols - 1) * gap)) / 2
        
        for i, agent in enumerate(agents):
            row = i // cols
            col = i % cols
            x = start_x + col * (card_width + gap)
            y = 1.3 + row * (card_height + 0.2)
            
            self._add_agent_card(slide, agent, x, y, card_width, card_height)

    def _add_agent_card(self, slide, agent: Dict, x: float, y: float, 
                        width: float, height: float) -> None:
        """Add a single agent card with gradient-like appearance."""
        name = agent.get('name', '')
        level = agent.get('level', 1)
        description = agent.get('description', '')
        competitors = agent.get('competitors', [])
        
        # Color based on level
        if level == 0:
            bg_color = "#11998e"  # Green for orchestrator
        elif level == 2:
            bg_color = "#667eea"  # Purple for synthesizer
        else:
            bg_color = "#0078d4"  # Blue for Level 1
        
        # Card background
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(y), Inches(width), Inches(height)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = self._hex_to_rgb(bg_color)
        shape.line.fill.background()
        
        # Level badge
        badge = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.1), Inches(1.0), Inches(0.25))
        tf = badge.text_frame
        p = tf.paragraphs[0]
        p.text = f"LEVEL {level}"
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        
        # Agent name
        name_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.4), Inches(width - 0.2), Inches(0.4))
        tf = name_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        
        # Description
        if description:
            desc_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.85), Inches(width - 0.2), Inches(0.6))
            tf = desc_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = description
            p.font.size = Pt(10)
            p.font.color.rgb = RGBColor(230, 230, 230)
        
        # Competitors (if any)
        if competitors:
            comp_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + height - 0.4), Inches(width - 0.2), Inches(0.3))
            tf = comp_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = " | ".join(competitors[:4])  # Max 4 competitors
            p.font.size = Pt(8)
            p.font.color.rgb = RGBColor(200, 200, 200)

    def _populate_metric_boxes_slide(self, slide, config: Dict) -> None:
        """Populate a slide with large metric/stat boxes."""
        # Remove template placeholders first
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        metrics = config.get('metrics', [])
        
        # Set title
        self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        # Calculate positions
        num_metrics = len(metrics)
        box_width = 3.5
        box_height = 2.5
        gap = 0.4
        
        total_width = num_metrics * box_width + (num_metrics - 1) * gap
        start_x = (13.333 - total_width) / 2
        
        for i, metric in enumerate(metrics):
            x = start_x + i * (box_width + gap)
            self._add_metric_box(slide, metric, x, 2.0, box_width, box_height)

    def _add_metric_box(self, slide, metric: Dict, x: float, y: float,
                        width: float, height: float) -> None:
        """Add a single metric box with large number and label."""
        value = metric.get('value', '')
        label = metric.get('label', '')
        description = metric.get('description', '')
        color = metric.get('color', 'ms_blue')
        
        # Box background
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(y), Inches(width), Inches(height)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS.get(color, self.COLORS["ms_blue"]))
        shape.line.fill.background()
        
        # Large value
        val_box = slide.shapes.add_textbox(Inches(x), Inches(y + 0.3), Inches(width), Inches(1.0))
        tf = val_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(value)
        p.font.size = Pt(48)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        # Label
        label_box = slide.shapes.add_textbox(Inches(x), Inches(y + 1.4), Inches(width), Inches(0.5))
        tf = label_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        # Description
        if description:
            desc_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 1.9), Inches(width - 0.2), Inches(0.5))
            tf = desc_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = description
            p.font.size = Pt(10)
            p.font.color.rgb = RGBColor(220, 220, 220)
            p.alignment = PP_ALIGN.CENTER

    def _populate_process_flow_slide(self, slide, config: Dict) -> None:
        """Populate a slide with a horizontal process flow."""
        # Remove template placeholders first
        self._remove_placeholder_shapes(slide)
        
        title = config.get('title', '')
        steps = config.get('steps', [])
        
        # Set title
        self._add_title_textbox(slide, title, 0.5, 0.3, 12.333, size=28)
        
        num_steps = len(steps)
        if num_steps == 0:
            return
            
        # Calculate positions
        step_width = 2.0
        arrow_width = 0.8
        total_width = num_steps * step_width + (num_steps - 1) * arrow_width
        start_x = (13.333 - total_width) / 2
        
        for i, step in enumerate(steps):
            x = start_x + i * (step_width + arrow_width)
            self._add_process_step(slide, step, x, 2.5, step_width, i + 1)
            
            # Add arrow between steps
            if i < num_steps - 1:
                arrow_x = x + step_width + 0.1
                self._add_flow_arrow(slide, arrow_x, 3.5, arrow_width - 0.2)

    def _add_process_step(self, slide, step: Dict, x: float, y: float,
                          width: float, number: int) -> None:
        """Add a single process step with number circle and description."""
        title = step.get('title', step) if isinstance(step, dict) else step
        description = step.get('description', '') if isinstance(step, dict) else ''
        duration = step.get('duration', '') if isinstance(step, dict) else ''
        
        # Number circle
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(x + width/2 - 0.3), Inches(y), Inches(0.6), Inches(0.6)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        circle.line.fill.background()
        
        # Number text
        num_box = slide.shapes.add_textbox(Inches(x + width/2 - 0.3), Inches(y + 0.08), Inches(0.6), Inches(0.5))
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(number)
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        # Title
        title_box = slide.shapes.add_textbox(Inches(x), Inches(y + 0.8), Inches(width), Inches(0.6))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        p.alignment = PP_ALIGN.CENTER
        
        # Description
        if description:
            desc_box = slide.shapes.add_textbox(Inches(x), Inches(y + 1.4), Inches(width), Inches(0.8))
            tf = desc_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = description
            p.font.size = Pt(9)
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
            p.alignment = PP_ALIGN.CENTER
        
        # Duration badge
        if duration:
            dur_box = slide.shapes.add_textbox(Inches(x + width/2 - 0.4), Inches(y + 2.2), Inches(0.8), Inches(0.3))
            tf = dur_box.text_frame
            p = tf.paragraphs[0]
            p.text = duration
            p.font.size = Pt(9)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_orange"])
            p.alignment = PP_ALIGN.CENTER

    def _add_flow_arrow(self, slide, x: float, y: float, width: float) -> None:
        """Add a flow arrow between process steps."""
        arrow = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(0.5))
        tf = arrow.text_frame
        p = tf.paragraphs[0]
        p.text = "→"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        p.alignment = PP_ALIGN.CENTER

    def _populate_bullets(self, text_frame, bullets: List[str]) -> None:
        """Populate a text frame with bullet points."""
        # Clear existing paragraphs except first
        while len(text_frame.paragraphs) > 1:
            p = text_frame.paragraphs[-1]._p
            text_frame._txBody.remove(p)

        for i, bullet in enumerate(bullets):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.paragraphs[-1]._p.addnext(text_frame.paragraphs[0]._p.makeelement('{http://schemas.openxmlformats.org/drawingml/2006/main}p', {}))
                p = text_frame.paragraphs[-1]

            p.text = bullet
            self._style_text(p, "body")

    def _style_text(self, paragraph, style: str) -> None:
        """Apply font styling to a paragraph."""
        font_config = self.FONTS.get(style, self.FONTS["body"])
        if paragraph.runs:
            for run in paragraph.runs:
                run.font.name = font_config["name"]
                run.font.size = Pt(font_config["size"])
        else:
            paragraph.font.name = font_config["name"]
            paragraph.font.size = Pt(font_config["size"])

    # ==================== HELPER METHODS FOR CONTENT ====================

    def _add_title_textbox(self, slide, text: str, x: float, y: float, width: float, 
                            size: int = 44, color: str = None) -> None:
        """Add a title text box."""
        textbox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(1))
        tf = textbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = self.FONTS["title"]["name"]
        p.font.size = Pt(size)
        # Use provided color or default to dark_gray
        text_color = color if color else self.COLORS["dark_gray"]
        p.font.color.rgb = self._hex_to_rgb(text_color)

    def _add_subtitle_textbox(self, slide, text: str, x: float, y: float, width: float,
                              color: str = None) -> None:
        """Add a subtitle text box."""
        textbox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(0.6))
        tf = textbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = self.FONTS["subtitle"]["name"]
        p.font.size = Pt(self.FONTS["subtitle"]["size"])
        # Use provided color or default to medium_gray
        text_color = color if color else self.COLORS["medium_gray"]
        p.font.color.rgb = self._hex_to_rgb(text_color)

    def _add_bullet_textbox(self, slide, bullets: List[str], x: float, y: float, 
                            width: float, height: float, color: str = None) -> None:
        """Add a text box with bullet points."""
        textbox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
        tf = textbox.text_frame
        tf.word_wrap = True
        # Use provided color or default to dark_gray
        text_color = color if color else self.COLORS["dark_gray"]

        for i, bullet in enumerate(bullets):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {bullet}"
            p.font.name = self.FONTS["body"]["name"]
            p.font.size = Pt(self.FONTS["body"]["size"])
            p.font.color.rgb = self._hex_to_rgb(text_color)
            p.space_after = Pt(12)

    def _add_two_column_content(self, slide, left_title: str, right_title: str,
                                left_items: List[str], right_items: List[str]) -> None:
        """Add two-column content with titles and bullet points."""
        # Left column title
        left_header = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(5.8), Inches(0.5))
        tf = left_header.text_frame
        p = tf.paragraphs[0]
        p.text = left_title
        p.font.name = self.FONTS["body"]["name"]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        
        # Right column title
        right_header = slide.shapes.add_textbox(Inches(6.8), Inches(1.3), Inches(5.8), Inches(0.5))
        tf = right_header.text_frame
        p = tf.paragraphs[0]
        p.text = right_title
        p.font.name = self.FONTS["body"]["name"]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        
        # Left column bullets
        if left_items:
            left_content = slide.shapes.add_textbox(Inches(0.5), Inches(1.9), Inches(5.8), Inches(4.5))
            tf = left_content.text_frame
            tf.word_wrap = True
            for i, item in enumerate(left_items):
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = f"• {item}"
                p.font.name = self.FONTS["body"]["name"]
                p.font.size = Pt(16)
                p.font.color.rgb = self._hex_to_rgb(self.COLORS["dark_gray"])
                p.space_after = Pt(10)
        
        # Right column bullets
        if right_items:
            right_content = slide.shapes.add_textbox(Inches(6.8), Inches(1.9), Inches(5.8), Inches(4.5))
            tf = right_content.text_frame
            tf.word_wrap = True
            for i, item in enumerate(right_items):
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = f"• {item}"
                p.font.name = self.FONTS["body"]["name"]
                p.font.size = Pt(16)
                p.font.color.rgb = self._hex_to_rgb(self.COLORS["dark_gray"])
                p.space_after = Pt(10)

    def _add_comparison_content(self, slide, left_label: str, right_label: str,
                                left_items: List[str], right_items: List[str]) -> None:
        """Add comparison content to a slide."""
        # Left column header
        self._add_column_header(slide, left_label, 0.5, 1.8, 5.5, "ms_red")
        # Right column header
        self._add_column_header(slide, right_label, 7.0, 1.8, 5.5, "ms_blue")

        # Left items
        y_start = 2.5
        for i, item in enumerate(left_items):
            self._add_comparison_item(slide, item, 0.5, y_start + (i * 0.7), 5.5, "ms_red")

        # Right items
        for i, item in enumerate(right_items):
            self._add_comparison_item(slide, item, 7.0, y_start + (i * 0.7), 5.5, "ms_blue")

        # Arrow in the middle
        self._add_arrow(slide, 6.0, 3.5)

    def _add_column_header(self, slide, text: str, x: float, y: float, 
                           width: float, color: str) -> None:
        """Add a column header."""
        textbox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(0.5))
        tf = textbox.text_frame
        p = tf.paragraphs[0]
        p.text = text.upper()
        p.font.name = self.FONTS["body"]["name"]
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS[color])

    def _add_comparison_item(self, slide, text: str, x: float, y: float,
                             width: float, color: str) -> None:
        """Add a comparison item with bullet."""
        # Bullet circle
        bullet = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(x), Inches(y + 0.1),
            Inches(0.15), Inches(0.15)
        )
        bullet.fill.solid()
        bullet.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS[color])
        bullet.line.fill.background()

        # Text
        textbox = slide.shapes.add_textbox(Inches(x + 0.25), Inches(y), Inches(width - 0.25), Inches(0.6))
        tf = textbox.text_frame
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = self.FONTS["body"]["name"]
        p.font.size = Pt(16)
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["dark_gray"])

    def _add_arrow(self, slide, x: float, y: float) -> None:
        """Add an arrow shape."""
        textbox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(1), Inches(0.5))
        tf = textbox.text_frame
        p = tf.paragraphs[0]
        p.text = "→"
        p.font.size = Pt(36)
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        p.alignment = PP_ALIGN.CENTER

    def _add_quote_box(self, slide, quote: str, author: str) -> None:
        """Add a quote box."""
        # Quote background
        box = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(1), Inches(2),
            Inches(11.333), Inches(3)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
        box.line.fill.background()

        # Quote text
        textbox = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(10.333), Inches(2))
        tf = textbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f'"{quote}"'
        p.font.name = "Segoe UI Light"
        p.font.size = Pt(28)
        p.font.italic = True
        p.font.color.rgb = self._hex_to_rgb(self.COLORS["white"])
        p.alignment = PP_ALIGN.CENTER

        # Author
        if author:
            author_box = slide.shapes.add_textbox(Inches(1), Inches(5.2), Inches(11.333), Inches(0.5))
            tf = author_box.text_frame
            p = tf.paragraphs[0]
            p.text = f"— {author}"
            p.font.name = self.FONTS["caption"]["name"]
            p.font.size = Pt(16)
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
            p.alignment = PP_ALIGN.RIGHT

    def _add_stats_boxes(self, slide, prs, stats: List[Dict]) -> None:
        """Add statistics/metric boxes."""
        num_stats = len(stats)
        if num_stats == 0:
            return

        box_width = min(3.5, 11.0 / num_stats)
        spacing = (12.333 - (box_width * num_stats)) / (num_stats + 1)
        y_start = 2.0

        for i, stat in enumerate(stats):
            x = 0.5 + spacing + (i * (box_width + spacing))
            value = stat.get('value', '')
            label = stat.get('label', '')
            sublabel = stat.get('sublabel', '')

            # Box background
            box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                Inches(x), Inches(y_start),
                Inches(box_width), Inches(2.5)
            )
            box.fill.solid()
            box.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS["white"])
            box.line.color.rgb = self._hex_to_rgb(self.COLORS["light_gray"])
            box.line.width = Pt(1)

            # Value
            value_box = slide.shapes.add_textbox(
                Inches(x), Inches(y_start + 0.4),
                Inches(box_width), Inches(0.8)
            )
            tf = value_box.text_frame
            p = tf.paragraphs[0]
            p.text = str(value)
            p.font.name = "Segoe UI Light"
            p.font.size = Pt(48)
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
            p.alignment = PP_ALIGN.CENTER

            # Label
            label_box = slide.shapes.add_textbox(
                Inches(x), Inches(y_start + 1.4),
                Inches(box_width), Inches(0.5)
            )
            tf = label_box.text_frame
            p = tf.paragraphs[0]
            p.text = label
            p.font.name = self.FONTS["body"]["name"]
            p.font.size = Pt(16)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["dark_gray"])
            p.alignment = PP_ALIGN.CENTER

            # Sublabel
            if sublabel:
                sub_box = slide.shapes.add_textbox(
                    Inches(x), Inches(y_start + 1.9),
                    Inches(box_width), Inches(0.5)
                )
                tf = sub_box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = sublabel
                p.font.name = self.FONTS["caption"]["name"]
                p.font.size = Pt(12)
                p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
                p.alignment = PP_ALIGN.CENTER

    def _add_pipeline_boxes(self, slide, prs, steps: List[Dict]) -> None:
        """Add pipeline/process flow boxes."""
        num_steps = len(steps)
        if num_steps == 0:
            return

        # Calculate dimensions
        total_width = 12.333
        step_width = (total_width - 1) / num_steps
        y_start = 2.5

        for i, step in enumerate(steps):
            x = 0.5 + (i * step_width)
            label = step.get('label', f'Step {i+1}')
            description = step.get('description', '')
            number = step.get('number', i + 1)

            # Circle with number
            circle = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(x + (step_width/2) - 0.3), Inches(y_start),
                Inches(0.6), Inches(0.6)
            )
            circle.fill.solid()
            circle.fill.fore_color.rgb = self._hex_to_rgb(self.COLORS["ms_blue"])
            circle.line.fill.background()

            # Number in circle
            tf = circle.text_frame
            p = tf.paragraphs[0]
            p.text = str(number)
            p.font.name = self.FONTS["body"]["name"]
            p.font.size = Pt(18)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["white"])
            p.alignment = PP_ALIGN.CENTER

            # Label below circle
            label_box = slide.shapes.add_textbox(
                Inches(x), Inches(y_start + 0.8),
                Inches(step_width), Inches(0.5)
            )
            tf = label_box.text_frame
            p = tf.paragraphs[0]
            p.text = label
            p.font.name = self.FONTS["body"]["name"]
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = self._hex_to_rgb(self.COLORS["dark_gray"])
            p.alignment = PP_ALIGN.CENTER

            # Description
            if description:
                desc_box = slide.shapes.add_textbox(
                    Inches(x), Inches(y_start + 1.3),
                    Inches(step_width), Inches(0.5)
                )
                tf = desc_box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = description
                p.font.name = self.FONTS["caption"]["name"]
                p.font.size = Pt(12)
                p.font.color.rgb = self._hex_to_rgb(self.COLORS["medium_gray"])
                p.alignment = PP_ALIGN.CENTER

            # Arrow to next step
            if i < num_steps - 1:
                arrow_x = x + step_width - 0.3
                arrow_box = slide.shapes.add_textbox(
                    Inches(arrow_x), Inches(y_start + 0.1),
                    Inches(0.5), Inches(0.5)
                )
                tf = arrow_box.text_frame
                p = tf.paragraphs[0]
                p.text = "→"
                p.font.size = Pt(24)
                p.font.color.rgb = self._hex_to_rgb(self.COLORS["light_gray"])
                p.alignment = PP_ALIGN.CENTER

    def _save_presentation(self, prs: Presentation, filename: str, kwargs: Dict) -> str:
        """Save the presentation to file."""
        if not filename.endswith('.pptx'):
            filename = f"{filename}.pptx"

        # Get customer name for subfolder organization
        customer = kwargs.get('customer', '')
        
        # Build output directory - create customer subfolder if specified
        base_output_dir = kwargs.get('output_dir', os.path.join(self.base_path, 'docs', 'ppt'))
        if customer:
            # Sanitize customer name for folder (lowercase, replace spaces with underscores)
            customer_folder = customer.lower().replace(' ', '_').replace('-', '_')
            customer_folder = ''.join(c for c in customer_folder if c.isalnum() or c == '_')
            output_dir = os.path.join(base_output_dir, customer_folder)
        else:
            output_dir = base_output_dir
            
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        local_path = os.path.join(output_dir, filename)

        try:
            prs.save(local_path)
        except Exception as e:
            # Fallback to temp directory
            import tempfile
            local_path = os.path.join(tempfile.gettempdir(), filename)
            prs.save(local_path)

        result = {
            "status": "success",
            "filename": filename,
            "local_path": os.path.abspath(local_path),
            "customer": customer if customer else "none",
            "customer_folder": output_dir,
            "template_used": kwargs.get('template', 'BaseTemplateBlue')
        }

        return json.dumps(result, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
