import gradio as gr
import requests

API_URL = "http://127.0.0.1:8000/generate"


def generate(language, category, difficulty, experience,
             company, role, count, answer_type):

    payload = {
        "language": language,
        "category": category,
        "difficulty": difficulty,
        "experience": experience,
        "company": company,
        "role": role,
        "count": int(count),
        "answer_type": answer_type
    }

    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            return response.json().get("result", "No result found")
        else:
            return f"Error {response.status_code}\n{response.text}"

    except requests.exceptions.ConnectionError:
        return "Cannot connect to FastAPI server. Start the backend first."

    except Exception as e:
        return str(e)


demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Dropdown(
            choices=["Python", "Java", "C", "C++", "JavaScript", "SQL"],
            value="Python",
            label="Programming Language"
        ),

        gr.Dropdown(
            choices=["Technical", "HR", "Coding", "System Design", "Aptitude"],
            value="Technical",
            label="Interview Category"
        ),

        gr.Dropdown(
            choices=["Beginner", "Intermediate", "Advanced"],
            value="Beginner",
            label="Difficulty"
        ),

        gr.Dropdown(
            choices=["Fresher", "1-3 Years", "3-5 Years", "5+ Years"],
            value="Fresher",
            label="Experience"
        ),

        gr.Dropdown(
            choices=[
                "Google",
                "Microsoft",
                "Amazon",
                "Infosys",
                "TCS",
                "Wipro",
                "Accenture",
                "Capgemini",
                "Deloitte"
            ],
            value="Google",
            label="Company"
        ),

        gr.Textbox(
            value="Python Developer",
            label="Job Role"
        ),

        gr.Slider(
            minimum=5,
            maximum=20,
            step=5,
            value=10,
            label="Number of Questions"
        ),

        gr.Radio(
            choices=["Questions Only", "Questions + Answers"],
            value="Questions Only",
            label="Output Type"
        )
    ],

    outputs=gr.Textbox(
        label="Interview Output",
        lines=20
    ),

    title="AI Interview Preparation Assistant",
    description="Generate interview questions using Gemini AI."
)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)

demo.launch()