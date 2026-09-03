from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain

def run_research_pipeline(topic : str) -> dict:

    state = {}

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    import datetime
    current_date = datetime.datetime.now().strftime("%B %d, %Y")
    sys_prompt_search = f"You are a search agent. Today's date is {current_date}. You MUST include the exact source URLs in your final response. NEVER fabricate or simulate information. If you cannot find any URLs, state that clearly instead of inventing things."
    
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [
            ("system", sys_prompt_search),
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })
    state["search_results"] = search_result['messages'][-1].content

    print("\n search result ",state['search_results'])

    #step 2 - reader agent 
    print("\n"+" ="*50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("="*50)

    sys_prompt_reader = "You are a reader agent. NEVER fabricate or simulate a news article or scrape process. If no URLs are provided, state that you cannot proceed. Extract all relevant URLs from the search results and pass them as a list to the scrape_urls_parallel tool to read them all at once. If scraping fails, report the error instead of inventing content."
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            ("system", sys_prompt_reader),
            ("user",
            f"Based on the following search results about '{topic}', "
            f"extract the relevant URLs and scrape them for deeper content.\n\n"
            f"Search Results:\n{state['search_results']}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nscraped content: \n", state['scraped_content'])

    #step 3 - writer chain 

    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    import sys
    full_report = ""
    for chunk in writer_chain.stream({
        "topic" : topic,
        "research" : research_combined
    }):
        full_report += chunk
        sys.stdout.write(chunk)
        sys.stdout.flush()
    state["report"] = full_report
    print("\n")

    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)

    full_critic = ""
    for chunk in critic_chain.stream({
        "report": state['report']
    }):
        full_critic += chunk
        sys.stdout.write(chunk)
        sys.stdout.flush()
    state["feedback"] = full_critic
    print("\n")

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)
