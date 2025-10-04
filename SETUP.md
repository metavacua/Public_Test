# Project Setup and Configuration

## Overview

This project consists of a collection of standalone React components designed to run in a specific, sandboxed "Canvas" environment. They are not part of a traditional Node.js/npm project. Instead of a build step, all dependencies, including React itself, are expected to be loaded at runtime, typically from a Content Delivery Network (CDN).

The main application is the `DeveloperDashboard.jsx`, which serves as a control panel for developing and managing other components. It includes a "Component Manager" for creating new components from boilerplate and a "Test Generator" for scaffolding test files.

The `JulesIntrospector.jsx` component is a comprehensive introspection tool that combines the functionality of several previous components.

## Core Requirements

### 1. Execution Environment

- **Host HTML File:** A parent `index.html` file is required to host the components.
- **React & ReactDOM:** These libraries must be loaded globally, usually via `<script>` tags from a CDN, before any component scripts are executed.
- **Root Element:** The host HTML file must contain a root DOM element (e.g., `<div id="root"></div>`) where the React component will be mounted.

### 2. Dependencies

The components rely on several external libraries being available in the global scope. These should be included in the host HTML file.

- **React:** `https://unpkg.com/react@18/umd/react.development.js`
- **ReactDOM:** `https://unpkg.com/react-dom@18/umd/react-dom.development.js`
- **Babel (for JSX):** `https://unpkg.com/@babel/standalone/babel.min.js` (Required to transpile JSX in the browser)

**Component-Specific Dependencies:**

- **`JulesIntrospector.jsx`**:
  - `acorn`: `https://unpkg.com/acorn/dist/acorn.js`
  - `estraverse`: `https://unpkg.com/estraverse/estraverse.js`

### 3. Configuration (Global Variables)

Several components expect global JavaScript variables to be defined in the `window` scope by the host environment. These are used for backend integration and authentication.

- **`__firebase_config`**: (String or Object) A Firebase configuration object.
- **`__app_id`**: (String) A unique identifier for the application instance.
- **`__initial_auth_token`**: (String) A JWT token for initial Firebase authentication.
- **`GEMINI_API_KEY`**: (String) An API key for the Google Gemini API.

### 4. Running the Application

The application is run by opening the `index.html` file in a web browser. A local web server is required to serve the files.

The `DeveloperDashboard.jsx` component is loaded by default. It dynamically populates its UI by fetching a `manifest.json` file, which lists all available `.jsx` components in the `src/` directory.

To update the manifest, run the following command:
`node tools/create_manifest.js`

This setup provides the necessary framework to run and test the provided standalone tools.