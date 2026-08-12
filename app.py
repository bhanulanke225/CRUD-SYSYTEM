
from pathlib import Path
import tempfile
import streamlit as st


# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Python File Manager",
    page_icon="📁",
    layout="centered"
)


# ================= SESSION STORAGE =================

if "folder" not in st.session_state:
    st.session_state.folder = Path(tempfile.mkdtemp())


folder = st.session_state.folder


# ================= FILE FUNCTIONS =================

def get_file_path(name):
    """
    Creates a safe file path inside the user's session folder.
    """
    name = Path(name).name
    return folder / name


def create_file(name, data):

    if not name:
        st.warning("Please enter a file name.")
        return

    path = get_file_path(name)

    if path.exists():
        st.info("File already exists.")
    else:
        with open(path, "w") as f:
            f.write(data)

        st.success("✓ File created successfully.")


def read_file(name):

    if not name:
        st.warning("Please enter a file name.")
        return

    path = get_file_path(name)

    if path.exists():

        with open(path, "r") as f:
            data = f.read()

        st.session_state.content = data

        st.success("✓ File loaded successfully.")

    else:
        st.error("File does not exist.")


def append_file(name, data):

    if not name:
        st.warning("Please enter a file name.")
        return

    path = get_file_path(name)

    if path.exists():

        with open(path, "a") as f:
            f.write("\n" + data)

        st.success("✓ Content appended successfully.")

    else:
        st.error("File does not exist.")


def overwrite_file(name, data):

    if not name:
        st.warning("Please enter a file name.")
        return

    path = get_file_path(name)

    if path.exists():

        with open(path, "w") as f:
            f.write(data)

        st.success("✓ File overwritten successfully.")

    else:
        st.error("File does not exist.")


def delete_file(name):

    if not name:
        st.warning("Please enter a file name.")
        return

    path = get_file_path(name)

    if path.exists():

        path.unlink()

        st.success("✓ File deleted successfully.")

    else:
        st.error("File does not exist.")


# ================= SESSION STATE =================

if "content" not in st.session_state:
    st.session_state.content = ""


# ================= CUSTOM UI =================

st.markdown(
    """
    <style>

    .main {
        background-color: #0F172A;
    }

    .title {
        font-size: 42px;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 0;
    }

    .subtitle {
        color: #94A3B8;
        font-size: 17px;
        margin-bottom: 30px;
    }

    .card {
        background-color: #1E293B;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 20px;
    }

    .section-title {
        color: #94A3B8;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ================= HEADER =================

st.markdown(
    '<div class="title">📁 FILE MANAGER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Simple file management using Python & Streamlit'
    '</div>',
    unsafe_allow_html=True
)


# ================= FILE NAME =================

st.markdown(
    '<div class="section-title">FILE NAME</div>',
    unsafe_allow_html=True
)

filename = st.text_input(
    "File Name",
    placeholder="example.txt",
    label_visibility="collapsed"
)


# ================= CONTENT =================

st.markdown(
    '<div class="section-title">FILE CONTENT</div>',
    unsafe_allow_html=True
)

content = st.text_area(
    "File Content",
    value=st.session_state.content,
    height=250,
    placeholder="Write your file content here...",
    label_visibility="collapsed"
)


# ================= BUTTONS =================

st.markdown(
    '<div class="section-title">FILE OPERATIONS</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4, col5 = st.columns(5)


with col1:
    create = st.button(
        "CREATE",
        use_container_width=True
    )

with col2:
    read = st.button(
        "READ",
        use_container_width=True
    )

with col3:
    append = st.button(
        "APPEND",
        use_container_width=True
    )

with col4:
    overwrite = st.button(
        "OVERWRITE",
        use_container_width=True
    )

with col5:
    delete = st.button(
        "DELETE",
        use_container_width=True
    )


# ================= BUTTON ACTIONS =================

if create:
    create_file(filename, content)


if read:
    read_file(filename)


if append:
    append_file(filename, content)


if overwrite:

    confirm = st.checkbox(
        "Confirm overwrite",
        key="overwrite_confirm"
    )

    if confirm:
        overwrite_file(filename, content)
    else:
        st.warning("Please confirm overwrite.")


if delete:

    confirm = st.checkbox(
        "Confirm deletion",
        key="delete_confirm"
    )

    if confirm:
        delete_file(filename)
    else:
        st.warning("Please confirm deletion.")


# ================= FILE LIST =================

st.markdown("---")

st.markdown(
    "### Files in your session"
)

files = list(folder.iterdir())

if files:

    for file in files:

        st.write(
            f"📄 **{file.name}**"
        )

else:

    st.caption(
        "No files created yet."
    )


# ================= FOOTER =================

st.markdown("---")

st.caption(
    "Built with Python • pathlib • Streamlit"
)

