import streamlit as st
import pandas as pd

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Anela Keke | Biochemistry Portfolio",
    page_icon="🧬",
    layout="wide"
)

# -------------------------------
# Header
# -------------------------------
st.markdown(
    """
    <h1 style='text-align: center; color: #2E8B57;'>🧬 Academic Profile</h1>
    <h3 style='text-align: center;'>Anela Keke | MSc Biochemistry</h3>
    <hr>
    """,
    unsafe_allow_html=True
)



# --------------------------------------------------
# Sidebar Navigation
# --------------------------------------------------
st.sidebar.title("📘 Navigation")
page = st.sidebar.radio(
    "Go to:",
    [
        "About Me",
        "Research Interests",
        "Skills",
        "Mini Data Lab",
        
    ]
)

# --------------------------------------------------
# ABOUT ME
# --------------------------------------------------
if page == "About Me":
    col1, col2 = st.columns([1, 2])

    with col1:
        st.image(
            "https://media.licdn.com/dms/image/v2/D4D10AQFsoEr1unhypA/image-shrink_1280/image-shrink_1280/0/1717579333423?e=2147483647&v=beta&t=ux4VULYnMEN9dJUEVgShFEcPJyrhVbhO8L8awsXGa28",
            caption="Biochemistry and Molecular Research",
            use_container_width=True
        )

    with col2:
        st.subheader("👩🏽‍🔬 Profile Overview")
        st.write(
            """
            Passionate MSc Biochemistry student with interests in metabolomics, computational biology, 
            and data-driven biological research.
            """
        )

        st.success("🎓 Specialization: Metabolomics")
        st.info("🏫 Institution: University of Johannesburg")


# --------------------------------------------------
# RESEARCH INTERESTS
# --------------------------------------------------
elif page == "Research Interests":
    st.title("🔬 Research Interests")
    st.markdown(
        "Exploring the intersection of **biochemistry, metabolomics, and computational analysis**."
    )

    # Use expanders for each key area
    with st.expander("🌱 Computational Metabolomics and Metabolite Profiling"):
        st.write(
            "Focus on analyzing metabolites using mass spectrometry, NMR, and computational tools "
            "to understand biological pathways and metabolite functions."
        )

    with st.expander("🌱 Plant–Microbe Interactions"):
        st.write(
            "Studying how beneficial microbes affect plant metabolism and stress response, "
            "leading to improved natural product biosynthesis."
        )

    with st.expander("🌱 Bioactive Secondary Metabolites from Medicinal Plants"):
        st.write(
            "Investigation of plant-derived bioactive compounds, their chemical diversity, "
            "and potential therapeutic applications."
        )

    with st.expander("🌱 Integration with Bioinformatics and Cheminformatics"):
        st.write(
            "Combining metabolomics data with computational models to predict bioactivity, "
            "discover novel compounds, and accelerate research."
        )

# --------------------------------------------------
# SKILLS
# --------------------------------------------------
elif page == "Skills":
    st.title("🛠 Skills Overview")

    # Use tabs for skill categories
    tabs = st.tabs(["🧪 Biochemistry & Metabolomics", "🧬 Computational & Bioinformatics", "💻 Programming & Data Analysis", "📝 Research & Academic Skills"])

    with tabs[0]:
        st.write("• Biochemical analysis and metabolite extraction")
        st.write("• Fundamentals of metabolomics and metabolite profiling")
        st.write("• Interpretation of metabolomics data in biological context")

    with tabs[1]:
        st.write("• Bioinformatics and in silico analysis ")
        st.write("• Structure–activity relationship (SAR) analysis")

    with tabs[2]:
        st.write("• Python (pandas, NumPy, Streamlit)")
        st.write("• Introductory R for statistical analysis")

    with tabs[3]:
        st.write("• Research and scientific writing")
        st.write("• Critical literature review and synthesis")
        st.write("• Research data interpretation and presentation")

# --------------------------------------------------
# MINI DATA LAB
# --------------------------------------------------
elif page == "Mini Data Lab":
    st.title("🧪 Mini Metabolomics Data Lab")
    st.markdown(
        "A visual overview of key metabolomics analyses in biochemical and computational research."
    )

    # Use expanders for each analysis type
    with st.expander("⚗️ Mass Spectrometry"):
        st.image(
# %%
            "https://covalx.com/wp-content/uploads/2023/08/Deconvoluted-High-Resolution-LC-MS.jpg",

            use_container_width=True
        )
        st.caption("Mass spectrometry allows identification and quantification of metabolites.")

    with st.expander("📊 Principal Component Analysis (PCA)"):
        st.image(
            "https://th.bing.com/th/id/R.fcd2b6c28e68d27810f8c7dda177b56b?rik=%2fc5EWmtuGv7i%2bg&riu=http%3a%2f%2fwww.sthda.com%2fenglish%2fsthda-upload%2ffigures%2fprincipal-component-methods%2f006-principal-component-analysis-individuals-factor-map-color-by-groups-1.png&ehk=Pd%2bm6Y2%2bR404n%2f453BfRC2Cm9%2bWIR0qlANwY7c72qH4%3d&risl=&pid=ImgRaw&r=0",
            use_container_width=True
        )
        st.caption("PCA helps visualize complex metabolomics data by reducing dimensions.")

    with st.expander("🔥 Heatmap Analysis"):
        st.image(
            "https://th.bing.com/th/id/OIP.s2AwX5c-jbqE3tnobOz3YgHaF7?o=7rm=3&rs=1&pid=ImgDetMain&o=7&rm=3",
            use_container_width=True
        )
        st.caption("Heatmaps show metabolite abundance patterns across samples.")

    with st.expander("🧬 Molecular Networking"):
        st.image(
            "https://pub.mdpi-res.com/metabolites/metabolites-09-00144/article_deploy/html/images/metabolites-09-00144-g006.png?1564574729",
            use_container_width=True
        )
        st.caption("Molecular networking clusters related metabolites to reveal structural relationships.")
         


# -------------------------------
# Footer
# -------------------------------
st.markdown(
    """
    <hr>
    <p p style='text-align: center; color: gray; font-size: 14px;'>
        © 2026 • CSS Streamlit Research Profile
    </p>
    """,
    unsafe_allow_html=True
    )