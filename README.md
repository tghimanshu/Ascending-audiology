# Ascending Audiology Management System

A Python-based desktop application for managing audiology cases, generating audiograms, and exporting reports.

## Overview

The Ascending Audiology Management System is a tool designed to help audiologists and clinic staff manage patient records and audiometric data efficiently. It provides a graphical user interface (GUI) for inputting patient details, plotting audiograms (both air conduction and bone conduction, masked and unmasked), calculating Pure Tone Averages (PTA), and generating professional PDF reports.

## Features

-   **Patient Management**: Create, view, update, and delete patient cases.
-   **Audiogram Plotting**: Interactive graph for plotting left and right ear thresholds.
    -   Supports various symbols: Air Conduction (AC), Bone Conduction (BC), Masked/Unmasked, No Response (NR), Sound Field (SF).
    -   Auto-draws connecting lines between points.
    -   Copy points between ears (LTR/RTL).
-   **Data Recording**:
    -   Otoscopy findings.
    -   Tuning Fork test results (Rinne & Weber).
    -   Speech Audiometry (SAT, SRT, WRS, ULC).
    -   Comments and Recommendations.
-   **Automated Calculations**: Calculates Pure Tone Average (PTA) automatically.
-   **Reporting**: Generates HTML-based reports and converts/prints them using Chrome/Selenium.
-   **Data Export**: Export all case data to CSV.

## Prerequisites

-   **Python 3.x**
-   **Google Chrome**: Required for generating PDF reports via Selenium.

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

3.  Ensure Google Chrome is installed on your system. The application uses `chromedriver-autoinstaller` to manage the driver.

## Usage

1.  Run the application:
    ```bash
    python main.py
    ```

2.  **New Case**: The application opens with a blank form for a new case.
3.  **Open Case**: Go to `File > Open` to view a list of saved cases. Double-click to open one.
4.  **Audiogram**:
    -   Select a symbol type from the buttons in the middle.
    -   Click on the graph (Red for Left Ear, Blue for Right Ear) to place points.
    -   Use `Remove Points` to delete points.
5.  **Submit/Update**: Click `Submit` to save a new case or `Update` to save changes to an existing one. This will also trigger the print dialog for the report.
6.  **Export**: Go to `File > Export` to save the database as a CSV file.

## Structure

-   `main.py`: The main entry point and application logic.
-   `ascending_audiology.db`: SQLite database file (created on first run).
-   `template/`: Contains HTML templates and assets for report generation.
-   `images/`: Contains icons used in the audiogram graph.

## License

[Insert License Here]
