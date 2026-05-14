import asyncio
from agents import orchestrator, research_agent, analyst_agent, writer_agent, designer_agent

def save_report(topic: str, report: str):
    filename = topic.lower().replace(" ", "_") + "_report.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
        f.flush()
    print(f"\n💾 Report saved as: {filename}")
    print(f"\n📄 Report length: {len(report)} characters")
    return filename

def run_pipeline(topic: str):
    """
    This is the main homie. The shot caller.
    Runs all agents in order and puts the report together.
    """
    print(f"\n{'='*50}")
    print(f"🚀 DEEP RESEARCH REPORTER STARTING UP")
    print(f"📌 Topic: {topic}")
    print(f"{'='*50}")

    # Step 1 — Orchestrator breaks topic into 3 angles
    angles = orchestrator(topic)

    # Step 2 — 3 research agents each tackle one angle
    # We pause 10 seconds between each one so we don't hit rate limits
    import time
    research_results = []
    for angle in angles:
        result = research_agent(angle, topic)
        research_results.append(result)
        print(f"⏳ Cooling down ese, hold tight...")
        time.sleep(10)

    # Step 3 — Analyst synthesizes everything
    insights = analyst_agent(topic, research_results)

    # Step 4 — Writer produces the final report
    report = writer_agent(topic, insights)

    # Step 5 — Designer turns report into HTML
    html_report = designer_agent(topic, report)

    # Step 6 — Save the markdown report
    filename = save_report(topic, report)

    # Step 7 — Save the HTML visual report
    html_filename = topic.lower().replace(" ", "_") + "_report.html"
    with open(html_filename, "w", encoding="utf-8") as f:
        f.write(html_report)
        f.flush()
    print(f"🎨 Visual report saved as: {html_filename}")

    # Step 8 — Open it automatically in your browser
    import webbrowser, os
    webbrowser.open(f"file://{os.path.abspath(html_filename)}")

# This is the entry point — when you run the program, it starts HERE
if __name__ == "__main__":
    topic = input("\n🎯 Enter your research topic: ")
    run_pipeline(topic)