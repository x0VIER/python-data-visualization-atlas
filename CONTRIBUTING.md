# Contributing to Python Data Visualization Atlas

We are thrilled that you are interested in contributing to the **Python Data Visualization Atlas**! Your contributions are invaluable in building a comprehensive, insightful, and inspiring resource for the data visualization community. By sharing your expertise, you help empower countless individuals to craft compelling stories with their data.

This document provides guidelines for contributing to the repository. Please take a moment to review it to ensure a smooth and effective collaboration process.

## How to Contribute

We welcome contributions in various forms, including:

*   **Adding New Visualization Examples:** Create new examples for chart types not yet covered, or provide alternative implementations for existing ones using different libraries or techniques. Each new example should:
    *   Be placed in an appropriate subdirectory under `charts/` (e.g., `charts/new_category/your_plot_name/`).
    *   Include a clear, well-commented Python script (`.py`) or Jupyter Notebook (`.ipynb`).
    *   Provide a `README.md` explaining the plot, its purpose, data requirements, and interpretation.
    *   List specific dependencies in a `requirements.txt` file within its directory.
*   **Improving Existing Examples:** Refine existing code for clarity, efficiency, or adherence to best practices. Enhance explanations, add more insightful comments, or update examples to use newer library features.
*   **Developing New Visualization Categories:** If you identify a significant area of data visualization not adequately covered, propose and create a new category with relevant examples.
*   **Enhancing Documentation:** Improve existing `README.md` files, add advanced tutorials on visualization principles, data storytelling, or library-specific tips. Create comprehensive guides on choosing the right chart type or effective color palettes.
*   **Fixing Bugs:** Identify and resolve any issues or bugs found in the code or documentation, ensuring the accuracy and reliability of the atlas.
*   **Data Preparation & Cleaning:** Contribute scripts or notebooks that demonstrate best practices for preparing and cleaning data specifically for visualization purposes.

### Contribution Workflow

1.  **Fork the Repository:** Start by forking this repository to your own GitHub account. This creates a personal copy where you can make your changes.

2.  **Clone Your Fork:** Clone your forked repository to your local machine to begin working on your contributions:

    ```bash
    git clone https://github.com/YOUR_USERNAME/python-data-visualization-atlas.git
    cd python-data-visualization-atlas
    ```

3.  **Create a New Branch:** Create a new branch for your changes. This keeps your work organized and separate from the main branch, making it easier to manage and review:

    ```bash
    git checkout -b feature/add-interactive-heatmap
    ```

4.  **Make Your Changes:** Implement your new visualization, improvement, or bug fix. Please adhere to the following guidelines:

    *   **Clarity & Readability:** Write clean, well-commented code. Ensure your explanations are easy to understand for both beginners and experienced users.
    *   **Best Practices:** Follow Python best practices (e.g., PEP 8) and data visualization principles (e.g., Tufte, Few). Utilize type hinting where appropriate.
    *   **Reproducibility:** Ensure your examples are self-contained and reproducible. If external data is used, provide clear instructions on how to obtain it or include a small sample.
    *   **Testing:** While not strictly a software project, ensure your visualizations render correctly and your code runs without errors. For complex contributions, consider adding automated tests.
    *   **Documentation:** Provide clear, concise, and accurate documentation for all contributions, including inline comments, docstrings, and updates to relevant `README.md` files.

5.  **Commit Your Changes:** Commit your changes with a clear and descriptive commit message. A good commit message helps us understand the purpose of your contribution. Please use a conventional commit style if possible (e.g., `feat: Add interactive heatmap with Plotly` or `docs: Improve explanation for line plots`).

    ```bash
    git add .
    git commit -m "feat: Add [Description of your contribution]"
    ```

6.  **Push to Your Fork:** Push your changes to your forked repository on GitHub:

    ```bash
    git push origin feature/add-interactive-heatmap
    ```

7.  **Create a Pull Request:** Go to the original `python-data-visualization-atlas` repository on GitHub. You should see a prompt to create a new pull request from your recently pushed branch. Fill out the pull request template with relevant information, explaining your changes and why they should be included.

## Review Process

All pull requests will undergo a thorough review by the maintainers. We are committed to providing constructive feedback and may suggest improvements to code, explanations, or visualization design to ensure the highest quality. Once approved, your contribution will be merged into the main project, and you will be credited for your valuable work.

Thank you for your interest in contributing to the **Python Data Visualization Atlas**! Your efforts help build a stronger and more insightful future for data visualization with Python.

