# --- This is our complete, final, self-contained interactive program ---

# -- Part 1: Define ALL the necessary variables and tools --
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.document_loaders import WebBaseLoader
from dotenv import load_dotenv, find_dotenv

# This line finds and loads your .env file
load_dotenv(find_dotenv())
print("✅ LensAI is booting up... API key loaded.")

# --- Initialize Core Components ---
# The AI Brain. We'll use a slightly creative temperature.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
# The simple text parser
parser = StrOutputParser()


# --- Stage 1: Analyze the Main Website for Brand Voice ---
def get_brand_voice(url):
    """
    Analyzes the main website to extract its brand voice and style.
    """
    print(f"\n🔎 Stage 1: Analyzing {url} to understand your brand voice...")
    analysis_prompt_template = """
    You are LensAI, an expert social media strategist specializing in the photography industry. 
    Your task is to perform a deep analysis of the following website content: {website_content}.

    Extract the core brand identity, including:
    1.  The primary photography style (e.g., wedding, portrait, landscape).
    2.  The overall tone and feeling (e.g., romantic, modern, adventurous).

    Synthesize this into a concise 'Brand Voice & Style Guide' document.
    """
    analysis_prompt = ChatPromptTemplate.from_template(analysis_prompt_template)
    
    try:
        loader = WebBaseLoader(url)
        docs = loader.load()
        website_content = " ".join([doc.page_content for doc in docs])[:8000]
    except Exception as e:
        print(f"❌ Error: Could not load the main website. Details: {e}")
        return None

    analysis_chain = analysis_prompt | llm | parser
    brand_voice_guide = analysis_chain.invoke({"website_content": website_content})
    
    print("✅ Brand Voice & Style Guide created successfully.")
    return brand_voice_guide


# --- NEW Stage 2: Analyze the Specific Album ---
def get_album_details(url):
    """
    Analyzes a specific album URL to get details for the post.
    """
    print(f"\n📸 Stage 2: Analyzing the specific album at {url}...")
    album_prompt_template = """
    You are LensAI. Your task is to analyze the content of this specific photo gallery page: {album_content}.

    Describe the key visual details, the mood, and the story of the photos in one or two sentences. 
    For example: 'This gallery captures Sarah and Tom's joyful and rustic outdoor wedding. Key moments include the emotional first dance and fun candid shots of the guests laughing.'
    """
    album_prompt = ChatPromptTemplate.from_template(album_prompt_template)
    
    try:
        loader = WebBaseLoader(url)
        docs = loader.load()
        album_content = " ".join([doc.page_content for doc in docs])[:8000]
    except Exception as e:
        print(f"❌ Error: Could not load the album URL. Details: {e}")
        return "A beautiful new photo gallery." # Return a generic description on error

    album_chain = album_prompt | llm | parser
    album_details = album_chain.invoke({"album_content": album_content})
    
    print("✅ Album details extracted.")
    return album_details

# --- Stage 3: Interactive Feedback Loop (Improved Version) ---
def refine_draft_with_new_idea(brand_voice_guide, user_feedback):
    """
    Creates a NEW post based on user feedback, using the original brand voice.
    """
    print("\n🔄 Stage 3: Creating a new post based on your idea...")
    
    # This new prompt tells the AI to create a new post, not revise the old one.
    refine_prompt_template = """
    You are LensAI. A user has provided a new idea for a social media post.
    Your task is to create a brand new post based on this idea.

    First, use the 'Brand Voice & Style Guide' to ensure the tone and style are correct.
    Then, create a new post based *only* on the 'User's New Idea'.

    **Brand Voice & Style Guide:**
    ---
    {brand_voice_document}
    ---

    **User's New Idea:**
    ---
    {user_feedback}
    ---

    Please provide a new, original draft for Facebook and another for Instagram.
    """
    refine_prompt = ChatPromptTemplate.from_template(refine_prompt_template)
    refine_chain = refine_prompt | llm | parser
    
    new_drafts = refine_chain.invoke({
        "brand_voice_document": brand_voice_guide,
        "user_feedback": user_feedback
    })
    
    print("✅ New draft created.")
    return new_drafts


# --- Main Program Execution (Improved Version) ---
def run_lens_ai():
    # 1. Get user input for BOTH URLs
    main_website_url = input("Welcome to LensAI! Please enter your main photography website URL: ")
    album_url = input("Now, please enter the URL of the specific album or gallery you want to post about: ")
    
    # 2. Run Stage 1: Analyze Brand Voice
    brand_guide = get_brand_voice(main_website_url)
    
    if brand_guide:
        # 3. Run Stage 2: Analyze Album Details
        album_details = get_album_details(album_url)
        
        # 4. Run Stage 3: Generate Initial Content
        drafts = generate_social_posts(brand_guide, album_details)
        
        # --- NEW REVISION LOOP ---
        current_drafts = drafts
        
        while True:
            print("\n\n--- DRAFTS FOR YOUR REVIEW ---")
            print("\n--- Facebook Draft ---")
            print(current_drafts.get("facebook", "No Facebook draft available."))
            print("\n--- Instagram Draft ---")
            print(current_drafts.get("instagram", "No Instagram draft available."))
            print("------------------------------")
            
            # 5. Ask for feedback
            feedback = input("\nWhat do you think? (Type a new idea, or 'looks good' to approve): ")
            
            # 6. Check for approval
            if feedback.lower().strip() == 'looks good':
                print("\n✨ Great! Your content is approved and ready to be published.")
                break # Exit the loop
            
            # 7. If not approved, create a completely new post based on the new idea
            print("\nGot it. Creating a new post based on your idea...")
            # We now call our new function, giving it the original brand guide and the new idea
            new_drafts_text = refine_draft_with_new_idea(brand_guide, feedback)
            
            # A simple way to re-assign the new drafts
            # A more robust solution would parse this text properly
            current_drafts = {
                "facebook": new_drafts_text,
                "instagram": "" # We clear the instagram draft for simplicity
            }
# --- Stage 3: Generate Social Media Posts ---
def generate_social_posts(brand_voice_guide, album_details):
    """
    Generates social media post drafts using both the brand guide and album details.
    """
    print("\n✍️ Stage 3: Drafting social media posts...")
    
    # --- Facebook Prompt ---
    fb_prompt_template = """
    Acting as LensAI, use the provided 'Brand Voice & Style Guide' and the specific 'Album Details' to create an engaging Facebook post. Tell a brief story about the album and include 3-5 relevant hashtags.

    **Brand Voice & Style Guide:**
    {brand_voice_document}

    **Specific Album Details:**
    {album_details}

    Now, create a new, original Facebook post draft.
    """
    fb_prompt = ChatPromptTemplate.from_template(fb_prompt_template)
    fb_chain = fb_prompt | llm | parser
    fb_draft = fb_chain.invoke({
        "brand_voice_document": brand_voice_guide,
        "album_details": album_details
    })
    
    # --- Instagram Prompt ---
    insta_prompt_template = """
    Acting as LensAI, use the provided 'Brand Voice & Style Guide' and the specific 'Album Details' to create a visually-focused Instagram caption. Include 7-10 relevant and trending hashtags.

    **Brand Voice & Style Guide:**
    {brand_voice_document}

    **Specific Album Details:**
    {album_details}

    Now, create a new, original Instagram post draft.
    """
    insta_prompt = ChatPromptTemplate.from_template(insta_prompt_template)
    insta_chain = insta_prompt | llm | parser
    insta_draft = insta_chain.invoke({
        "brand_voice_document": brand_voice_guide,
        "album_details": album_details
    })
    
    print("✅ Facebook and Instagram drafts are ready for review.")
    return {"facebook": fb_draft, "instagram": insta_draft}


# --- Main Program Execution (Upgraded Version) ---
# --- Main Program Execution (Final Version with "Start Over" loop) ---
def run_lens_ai():
    # This is the main loop that lets the user create multiple posts.
    while True: 
        # 1. Get user input for BOTH URLs
        main_website_url = input("Welcome to LensAI! Please enter your main photography website URL: ")
        album_url = input("Now, please enter the URL of the specific album or gallery you want to post about: ")
        
        # 2. Run Stage 1: Analyze Brand Voice
        brand_guide = get_brand_voice(main_website_url)
        
        if brand_guide:
            # 3. Run Stage 2: Analyze Album Details
            album_details = get_album_details(album_url)
            
            # 4. Run Stage 3: Generate Initial Content
            drafts = generate_social_posts(brand_guide, album_details)
            
            # --- This is the inner feedback loop for one post ---
            current_drafts = drafts
            while True:
                print("\n\n--- DRAFTS FOR YOUR REVIEW ---")
                print("\n--- Facebook Draft ---")
                print(current_drafts.get("facebook", "No Facebook draft available."))
                print("\n--- Instagram Draft ---")
                print(current_drafts.get("instagram", "No Instagram draft available."))
                print("------------------------------")
                
                # 5. Ask for feedback
                feedback = input("\nWhat do you think? (Type a new idea, or 'looks good' to approve): ")
                
                # 6. Check for approval
                if feedback.lower().strip() == 'looks good':
                    print("\n✨ Great! Your content is approved and ready to be published.")
                    break # This exits the INNER feedback loop
                
                # 7. If not approved, create a new post based on the feedback
                print("\nGot it. Creating a new post based on your idea...")
                new_drafts_text = refine_draft_with_new_idea(brand_guide, feedback)
                
                current_drafts = {
                    "facebook": new_drafts_text,
                    "instagram": "Please review the new Facebook post. A new Instagram post can be generated based on the final version."
                }
        
        # --- NEW CHANGE STARTS HERE ---
        # 8. After a post is approved, ask if the user wants to continue
        continue_choice = input("\nWould you like to create another post for a different album? (yes/no): ")
        if continue_choice.lower().strip() != 'yes':
            print("\nThank you for using LensAI. Goodbye! 👋")
            break # This exits the OUTER main loop and ends the program
        else:
            print("\nOkay, let's start over!")
            print("="*50)
        # --- NEW CHANGE ENDS HERE ---

# --- Run the Bot ---
# Make sure this line is at the very end of your script, outside of any function
run_lens_ai()