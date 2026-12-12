"""Available formatting checks; each rule has its own implementation."""


def default_checkers():
    # Imported on demand to keep the report types independent of rule modules.
    from oformleno.rules.r01_page_size import PageSizeChecker
    from oformleno.rules.r02_margins import MarginsChecker
    from oformleno.rules.r03_body_font import BodyFontChecker
    from oformleno.rules.r04_body_font_size import BodyFontSizeChecker
    from oformleno.rules.r05_body_line_spacing import BodyLineSpacingChecker
    from oformleno.rules.r06_structural_headings import StructuralHeadingChecker
    from oformleno.rules.r07_new_page import NewPageChecker
    from oformleno.rules.r08_figure_captions import FigureCaptionsChecker
    from oformleno.rules.r09_table_captions import TableCaptionsChecker
    from oformleno.rules.r10_page_numbers import PageNumbersChecker
    from oformleno.rules.r11_subheadings import SubheadingsChecker
    from oformleno.rules.r12_first_line_indent import FirstLineIndentChecker
    from oformleno.rules.r13_source_lines import SourceLinesChecker
    from oformleno.rules.r14_forbidden_sources import ForbiddenSourcesChecker
    from oformleno.rules.r15_table_continuation import TableContinuationChecker
    from oformleno.rules.r16_formulas import FormulasChecker
    from oformleno.rules.r17_appendices import AppendicesChecker

    return {
        "R01": PageSizeChecker(),
        "R02": MarginsChecker(),
        "R03": BodyFontChecker(),
        "R04": BodyFontSizeChecker(),
        "R05": BodyLineSpacingChecker(),
        "R06": StructuralHeadingChecker(),
        "R07": NewPageChecker(),
        "R08": FigureCaptionsChecker(),
        "R09": TableCaptionsChecker(),
        "R10": PageNumbersChecker(),
        "R11": SubheadingsChecker(),
        "R12": FirstLineIndentChecker(),
        "R13": SourceLinesChecker(),
        "R14": ForbiddenSourcesChecker(),
        "R15": TableContinuationChecker(),
        "R16": FormulasChecker(),
        "R17": AppendicesChecker(),
    }
