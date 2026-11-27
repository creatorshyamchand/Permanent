!pip install -q gradio

import json
import urllib.parse
import urllib.request
import gradio as gr

EXAMPLE_NUM = "9999999650"

def search_action(raw_val: str):
    val = (raw_val or "").replace("\u200b", "")
    num = val.strip()

    has_space = (" " in val)
    has_non_digit = any(not ch.isdigit() for ch in num)

    if has_non_digit:
        msg = "please enter a valid number"
        return f"<span style='color:#e74c3c;'>{msg}</span>", msg

    if has_space:
        msg = "please remove the space you enter and enter 10 digit number to find info"
        return f"<span style='color:#e74c3c;'>{msg}</span>", msg

    if not num or len(num) > 10:
        msg = "please enter a valid number"
        return f"<span style='color:#e74c3c;'>{msg}</span>", msg

    try:
        safe_num = urllib.parse.quote(num)
        url = f"http://127.0.0.1:8000/search/{safe_num}"
        with urllib.request.urlopen(url, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        formatted = json.dumps(data, indent=2, ensure_ascii=False)
        return "<span style='color:#2ecc71;'>Done</span>", formatted
    except Exception as e:
        err_msg = f"Error: {e}"
        return f"<span style='color:#e74c3c;'>{err_msg}</span>", err_msg

def clear_action():
    return "", "<span style='color:#9aa0a6;'>Example: 9999999650</span>", ""

with gr.Blocks(title="NumFindr V1", theme=gr.themes.Soft()) as demo:
    gr.Markdown("## NumFindr V1")
    gr.Markdown(f"Example number: **{EXAMPLE_NUM}** (max 10 digits)")

    mobile_input = gr.Textbox(
        label="Mobile",
        placeholder=f"Example: {EXAMPLE_NUM}",
        lines=1
    )

    with gr.Row():
        search_btn = gr.Button("Search", variant="primary")
        clear_btn = gr.Button("Clear", variant="secondary")

    status_box = gr.HTML(f"<span style='color:#9aa0a6;'>Example: {EXAMPLE_NUM}</span>")

    result_box = gr.Code(
        label="Result",
        language="json",
        lines=14,
        interactive=False
    )

    mobile_input.submit(fn=search_action, inputs=mobile_input, outputs=[status_box, result_box])
    search_btn.click(fn=search_action, inputs=mobile_input, outputs=[status_box, result_box])
    clear_btn.click(fn=clear_action, inputs=None, outputs=[mobile_input, status_box, result_box])

demo.launch(share=True, debug=False)