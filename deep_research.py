"""Deep research system using OpenAI agents."""

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager

load_dotenv(override=True)


async def run(query: str):
    async for chunk in ResearchManager().run(query):
        yield chunk


with gr.Blocks(
    theme=gr.themes.Default(primary_hue="sky"),
    title="Deep Research"
) as ui:
    gr.Markdown(
        """
        # Deep Research

        Research assistant with source analysis and actionable insights.
        """
    )

    with gr.Row():
        query_textbox = gr.Textbox(
            label="What topic would you like to research?",
            placeholder="e.g., 'Impact of AI on healthcare in 2024'",
            lines=2
        )

    with gr.Row():
        enhance_toggle = gr.Checkbox(
            label="Enable enhancements (clarification, credibility, actions)",
            value=False,
            info="Turn off if query gets blocked by clarification"
        )

    with gr.Row():
        run_button = gr.Button("Run Research", variant="primary")
        clear_button = gr.Button("Clear", variant="secondary")

    with gr.Tab("Results"):
        report = gr.Markdown(
            label="Full Report",
            value="Your research results will appear here..."
        )

    with gr.Tab("Status"):
        status_log = gr.Textbox(
            label="Research Status",
            lines=20,
            max_lines=500
        )

    def clear_all():
        return "", "", "Cleared. Enter a new research topic."

    async def run_enhanced(query: str, enable_enhancements: bool):
        if not query or not query.strip():
            yield "", "", "Please enter a research query."
            return

        manager = ResearchManager()
        status = "Starting research...\n"
        report_text = ""

        try:
            async for chunk in manager.run(query, enable_enhancements):
                status += chunk + "\n"

                # Check if this is the final report (starts with final report section)
                if "FINAL REPORT" in chunk:
                    report_text = chunk
                elif report_text:
                    report_text += "\n" + chunk

                yield query, report_text if report_text else "", status
        except Exception as e:
            error_msg = f"Error during research: {str(e)}"
            status += f"\n{error_msg}"
            yield query, report_text, status

    run_button.click(
        fn=run_enhanced,
        inputs=[query_textbox, enhance_toggle],
        outputs=[query_textbox, report, status_log]
    )

    query_textbox.submit(
        fn=run_enhanced,
        inputs=[query_textbox, enhance_toggle],
        outputs=[query_textbox, report, status_log]
    )

    clear_button.click(
        fn=clear_all,
        outputs=[query_textbox, report, status_log]
    )

ui.launch(inbrowser=True, share=False)

