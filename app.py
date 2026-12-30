import streamlit as st

st.set_page_config(
    page_title="AI Social Media Content Planner",
    page_icon="📱",
    layout="wide"
)

st.title("📱 AI Social Media Content Planner")

st.write(
    "Welcome! This tool helps businesses plan their social media "
    "content, create captions, and organise weekly posts."
)

st.info("Let's create consistent and engaging social media content!")
st.info("Let's create consistent and engaging social media content!")

st.header("1. Business Information")

business_name = st.text_input(
    "What is the name of your business?"
)

business_type = st.text_input(
    "What type of business do you operate?"
)

business_description = st.text_area(
    "Briefly describe your business and the products or services you offer."
)

st.header("2. Social Media Platform")

platform = st.selectbox(
    "Which social media platform do you want to use?",
    ["Instagram", "Facebook", "X (Twitter)", "LinkedIn"]
)

st.header("3. Target Audience and Writing Tone")

target_audience = st.text_input(
    "Who is your target audience?"
)

writing_tone = st.selectbox(
    "What writing tone do you prefer?",
    ["Professional", "Friendly", "Inspirational", "Funny", "Persuasive", "Educational"]
)

st.header("4. Gemini AI Content Generation")

if st.button("Generate Sample Content"):
    if not business_name or not business_type or not target_audience:
        st.warning("Please complete your business name, business type, and target audience.")
    else:
        try:
            from google import genai

            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            prompt = f"""
            Create one social media post for this business.

            Business name: {business_name}
            Business type: {business_type}
            Description: {business_description}
            Platform: {platform}
            Target audience: {target_audience}
            Writing tone: {writing_tone}

            Include an engaging caption and relevant hashtags.
            """

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            st.subheader("Your Generated Content")
            st.write(response.text)

        except Exception as e:
            st.error(f"Something went wrong: {e}")





st.header("5. Weekly Content Calendar")

from google import genai

def create_weekly_calendar(themes):
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    writing_prompt = f"""
    Create a seven-day social media content calendar.

    Use these planned themes:
    {themes}

    Business: {business_name}
    Business type: {business_type}
    Platform: {platform}
    Target audience: {target_audience}
    Writing tone: {writing_tone}

    For each day from Monday to Sunday, provide:
    1. Day
    2. Content theme
    3. Engaging caption
    4. Relevant hashtags

    Suggest general posting times, not business-specific
    optimal times.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=writing_prompt
    )

    return response.text


if st.button("Generate Weekly Content Calendar"):

    if not business_name or not business_type or not target_audience:
        st.warning("Please complete your business information first.")

    else:
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            st.write("Planning weekly content themes...")

            planning_prompt = f"""
            Plan seven different social media content themes,
            from Monday to Sunday.

            Business: {business_name}
            Business type: {business_type}
            Description: {business_description}
            Platform: {platform}
            Target audience: {target_audience}
            Writing tone: {writing_tone}

            Give one suitable theme for each day.
            """

            plan = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=planning_prompt
            )

            st.session_state["weekly_themes"] = plan.text

            st.write("Creating daily posts...")

            result = create_weekly_calendar(plan.text)

            st.session_state["calendar_editor"] = result

            st.success("Your weekly content calendar is ready!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")


if "calendar_editor" in st.session_state:

    st.subheader("6. Edit and Regenerate Content")

    if st.button("Regenerate Weekly Calendar"):

        try:
            with st.spinner("Creating a new weekly calendar..."):
                new_calendar = create_weekly_calendar(
                    st.session_state["weekly_themes"]
                )

                st.session_state["calendar_editor"] = new_calendar

            st.success("A new calendar has been generated!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    edited_calendar = st.text_area(
        "Edit your weekly content below:",
        key="calendar_editor",
        height=500
    )

    if st.button("Save My Edited Calendar"):
        st.session_state["saved_calendar"] = edited_calendar
        st.success("Your edited calendar has been saved!")

    st.download_button(
        label="Download My Weekly Calendar",
        data=edited_calendar,
        file_name="weekly_content_calendar.txt",
        mime="text/plain"
    )
