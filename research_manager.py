from agents import Runner, trace, gen_trace_id
from search_agent import search_agent
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent, ReportData
from email_agent import email_agent
from clarification_agent import clarification_agent, ClarificationResponse
from followup_agent import followup_agent, FollowUpPlan
from credibility_agent import credibility_agent, CredibilityReport
from action_agent import action_agent, ActionReport
from format_agent import format_agent, FormatResponse, FormatRequest
import asyncio


class ResearchManager:

    async def run(self, query: str, enable_enhancements: bool = True):
        """Run research with optional enhancements."""
        trace_id = gen_trace_id()
        with trace("Enhanced Research trace", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"

            original_query = query

            if enable_enhancements:
                yield "Analyzing query..."
                needs_clarification = await self.check_clarification(query)
                if needs_clarification.needs_clarification:
                    yield "Query needs clarification"
                    yield f"Questions: {', '.join(needs_clarification.questions)}"
                    yield "Please refine your query and try again"
                    return

            print("Starting research...")
            search_plan = await self.plan_searches(query)
            yield "Searches planned, starting to search..."
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            report = await self.write_report(query, search_results)

            if enable_enhancements:
                yield "Report written, analyzing sources..."
                credibility = await self.analyze_credibility(search_results)
                yield f"Found {len(credibility.trusted_sources)} trusted sources"

                yield "Extracting actionable insights..."
                actions = await self.extract_actions(report.markdown_report)
                yield f"Generated {len(actions.action_items)} action items"

            yield "Preparing email simulation..."
            await self.send_email(report)
            yield "Email simulation complete (no actual email sent)"

            yield "\n" + "="*80
            yield "FINAL REPORT"
            yield "="*80
            yield report.markdown_report

            if enable_enhancements:
                yield "\n" + "="*80
                yield "CREDIBILITY ANALYSIS"
                yield "="*80
                yield f"Overall Quality: {credibility.overall_quality}"
                yield f"Trusted Sources: {', '.join(credibility.trusted_sources[:5])}"
                if credibility.red_flags:
                    yield f"Red Flags: {', '.join(credibility.red_flags)}"

                yield "\n" + "="*80
                yield "ACTIONABLE INSIGHTS"
                yield "="*80
                yield actions.executive_summary
                yield f"\n{len(actions.action_items)} Action Items:"
                for action in actions.action_items[:5]:
                    yield f"  - {action.action} (Priority: {action.priority})"

            yield "\nResearch complete!"
        

    async def plan_searches(self, query: str) -> WebSearchPlan:
        print("Planning searches...")
        result = await Runner.run(
            planner_agent,
            f"Query: {query}",
        )
        print(f"Will perform {len(result.final_output.searches)} searches")
        return result.final_output_as(WebSearchPlan)

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        print("Searching...")
        num_completed = 0
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.searches]
        results = []
        for task in asyncio.as_completed(tasks):
            result = await task
            if result is not None:
                results.append(result)
            num_completed += 1
            print(f"Searching... {num_completed}/{len(tasks)} completed")
        print("Finished searching")
        return results

    async def search(self, item: WebSearchItem) -> str | None:
        input = f"Search term: {item.query}\nReason for searching: {item.reason}"
        try:
            result = await Runner.run(
                search_agent,
                input,
            )
            return str(result.final_output)
        except Exception:
            return None

    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        print("Thinking about report...")
        input = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(
            writer_agent,
            input,
        )

        print("Finished writing report")
        return result.final_output_as(ReportData)
    
    async def send_email(self, report: ReportData) -> None:
        print("Simulating email delivery (not actually sending)...")
        result = await Runner.run(
            email_agent,
            report.markdown_report,
        )
        print("Email simulation complete - check logs above")
        return report

    async def check_clarification(self, query: str) -> ClarificationResponse:
        result = await Runner.run(
            clarification_agent,
            f"Query: {query}",
        )
        return result.final_output_as(ClarificationResponse)

    async def follow_up_research(self, original_report: str, follow_up_query: str) -> str:
        print("Planning follow-up research...")
        result = await Runner.run(
            followup_agent,
            f"Original report summary: {original_report}\nFollow-up request: {follow_up_query}",
        )
        plan = result.final_output_as(FollowUpPlan)

        print("Performing additional searches...")
        additional_searches = []
        for search_term in plan.search_terms:
            print(f"Searching: {search_term}")
            result = await Runner.run(
                search_agent,
                f"Search term: {search_term}\nReason for searching: Follow-up research on {follow_up_query}",
            )
            if result.final_output:
                additional_searches.append(str(result.final_output))

        return "\n".join(additional_searches)

    async def analyze_credibility(self, search_results: list[str]) -> CredibilityReport:
        result = await Runner.run(
            credibility_agent,
            f"Search results to analyze: {search_results}",
        )
        return result.final_output_as(CredibilityReport)

    async def extract_actions(self, report: str) -> ActionReport:
        result = await Runner.run(
            action_agent,
            f"Report to analyze: {report}",
        )
        return result.final_output_as(ActionReport)

    async def generate_formats(self, report: str, formats: list[str], audience: str = "general") -> FormatResponse:
        format_request = FormatRequest(
            output_formats=formats,
            target_audience=audience,
            length_preference="standard",
            style="professional"
        )
        result = await Runner.run(
            format_agent,
            f"Report: {report}\nFormat request: {format_request.model_dump()}",
        )
        return result.final_output_as(FormatResponse)
