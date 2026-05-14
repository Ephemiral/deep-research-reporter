from tools import run_agent, WEB_SEARCH_TOOL

def orchestrator(topic: str) -> dict:
    """
    The orchestrator's job is to think about the topic and break it
    into 3 distinct research angles. It returns a list of 3 angles.
    """
    print(f"\n🧠 Orchestrator is planning research angles for: '{topic}'\n")

    result = run_agent(
        system_prompt="""You are a research planner. When given a topic, 
        you break it into exactly 3 distinct and interesting research angles.
        Respond with ONLY a numbered list like this:
        1. First angle
        2. Second angle
        3. Third angle
        Nothing else.""",
        tools=[WEB_SEARCH_TOOL],
        initial_message=f"Break this topic into 3 research angles: {topic}"
    )

    # Parse the 3 angles out of the numbered list
    lines = [l.strip() for l in result.strip().split("\n") if l.strip()]
    angles = []
    for line in lines:
        # Remove the "1. " "2. " "3. " prefix
        if line[0].isdigit():
            angles.append(line[2:].strip())

    print(f"📋 Research angles identified:")
    for i, angle in enumerate(angles, 1):
        print(f"   {i}. {angle}")

    return angles


def research_agent(angle: str, topic: str) -> str:
    """
    Each research agent gets one angle and searches the web to
    gather facts and information about it.
    """
    print(f"\n🔎 Research Agent starting: '{angle}'")

    result = run_agent(
        system_prompt="""You are a research specialist. Your job is to 
        search the web and gather the most relevant, current, and interesting 
        facts about a specific research angle. Be thorough. Use web search 
        to find real information. Write a detailed summary of what you find — 
        at least 3-4 solid paragraphs.""",
        tools=[WEB_SEARCH_TOOL],
        initial_message=f"Research this angle about {topic}: {angle}"
    )

    print(f"✅ Research Agent done: '{angle}'")
    return result


def analyst_agent(topic: str, research_results: list) -> str:
    """
    The analyst takes all 3 research results and synthesizes them
    into key insights and themes.
    """
    print(f"\n🔬 Analyst Agent synthesizing findings...")

    # Bundle all research into one message
    combined = ""
    for i, result in enumerate(research_results, 1):
        combined += f"\n\n--- Research Angle {i} ---\n{result}"

    result = run_agent(
        system_prompt="""You are an expert analyst. You receive research 
        from multiple angles on a topic and synthesize it into clear, 
        compelling key insights. Identify patterns, tensions, and the 
        most important takeaways. Be sharp and specific.""",
        tools=[],  # Analyst doesn't need web search — it works with existing research
        initial_message=f"Synthesize these research findings about '{topic}' into key insights:{combined}"
    )

    print(f"✅ Analyst Agent done.")
    return result


def writer_agent(topic: str, insights: str) -> str:
    """
    The writer takes the analyst's insights and produces a 
    polished, well-structured final report.
    """
    print(f"\n✍️  Writer Agent composing final report...")

    result = run_agent(
        system_prompt="""You are an expert writer and journalist. You take 
        research insights and write a polished, engaging, well-structured 
        report. Use clear headings, flowing prose, and make it genuinely 
        interesting to read. Format it in Markdown.""",
        tools=[],  # Writer doesn't search — it writes from the insights given
        initial_message=f"Write a comprehensive report on '{topic}' based on these insights:\n\n{insights}"
    )

    print(f"✅ Writer Agent done.")
    return result

def designer_agent(topic: str, report: str) -> str:
    """
    The designer takes the finished markdown report and turns it
    into a clean, visually appealing HTML page.
    """
    print(f"\n🎨 Designer Agent building your visual report ese...")

    result = run_agent(
        system_prompt="""You are an expert web designer and data visualizer. 
        You take research reports and transform them into beautiful, 
        professional HTML pages. Your designs are clean, modern, and easy 
        to read. You use:
        - Google Fonts (Inter) imported at the top
        - A professional color scheme (dark navy #1a2744 headers, white cards, 
          blue #3b82f6 accents)
        - Full width hero header with gradient background and large title
        - Content sections as white cards with box shadows
        - Key insights in colored callout boxes with left border accents
        - Investment recommendations in a styled grid layout
        - Risk factors in red-tinted warning boxes
        - Clean typography hierarchy with proper spacing
        - Responsive layout with max-width container
        - Footer with report metadata
        You output ONLY raw HTML — no markdown, no backticks, no explanation. 
        Just pure HTML starting with <!DOCTYPE html> and nothing else.
        Make it genuinely beautiful — like a real consulting firm report.""",
        tools=[],
        initial_message=f"""Transform this research report about '{topic}' 
        into a beautiful, complete HTML page. Include EVERY section and ALL 
        content — do not skip or summarize anything. Here is the full report:
        
        {report}""",
        model="claude-sonnet-4-20250514",
        max_tokens=16000
    )

    print(f"✅ Designer Agent done ese!")
    return result