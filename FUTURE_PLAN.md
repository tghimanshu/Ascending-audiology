# Future Plan (Phase 2)

This document outlines the proposed enhancements and features for the next phase of the Ascending Audiology Management System. Phase 1 has established a solid foundation for case management and audiogram plotting. Phase 2 aims to improve usability, robustness, and reporting capabilities.

## 1. Code Refactoring and Architecture

-   **Modularization**: Break down the monolithic `main.py` into smaller, manageable modules (e.g., `gui.py`, `database.py`, `audiogram.py`, `reporting.py`).
-   **Class-Based Structure**: Refactor the procedural code into a proper Object-Oriented design. The current nested function approach makes testing and maintenance difficult.
-   **Configuration Management**: Move hardcoded values (screen dimensions, colors, paths) into a configuration file.

## 2. Enhanced Data Management

-   **Database Migration**: Consider migrating to a more robust database system (e.g., PostgreSQL) if the data volume grows significantly, or optimize the SQLite schema.
-   **Data Validation**: Implement stricter input validation for patient details and audiometric values to prevent errors.
-   **Backup & Restore**: Add features to easily backup and restore the database.

## 3. Advanced Audiometry Features

-   **High Frequency Audiometry**: Add support for frequencies above 8kHz.
-   **Tympanometry Integration**: Add a section for inputting and graphing tympanometry data.
-   **Overlay Previous Audiograms**: Allow viewing a patient's previous audiograms overlaying the current one for comparison.

## 4. Reporting Improvements

-   **Native PDF Generation**: Replace the Selenium/Chrome dependency with a native Python PDF library (e.g., `ReportLab` or `WeasyPrint`) to make the application lighter and easier to deploy.
-   **Customizable Templates**: Allow users to customize the report header/footer (logo, clinic details) within the app settings.
-   **Email Integration**: Add functionality to email the report directly to the patient or referring doctor.

## 5. User Interface (UI) / User Experience (UX)

-   **Modern UI Framework**: Consider porting to a more modern GUI framework like `PyQt` or `CustomTkinter` for a better look and feel.
-   **Responsive Design**: Ensure the interface scales correctly on different screen resolutions.
-   **Keyboard Shortcuts**: Add keyboard shortcuts for common actions (e.g., switching symbols, saving).

## 6. Deployment and Distribution

-   **CI/CD Pipeline**: Set up automated testing and building.
-   **Cross-Platform Support**: Verify and package the application for macOS and Linux, in addition to Windows.
-   **Auto-Update**: Implement an auto-update mechanism.

## 7. Security

-   **User Authentication**: Implement a login system with roles (Admin, Audiologist, Staff).
-   **Data Encryption**: Encrypt sensitive patient data in the database.
