# 📊 Google Sheets Interactive Dashboard (Python)

## 📌 Project Overview
This project consists of a **Python-based interactive dashboard** that displays and organizes data from a **Google Sheets spreadsheet** in a clear, dynamic, and user-friendly graphical interface.  
The dashboard automatically reads data from Google Sheets, processes it, and presents it through interactive charts and tables, enabling users to explore and analyze information efficiently.

The application is designed for scenarios such as business monitoring, reports, analytics dashboards, and operational tracking, where real-time or frequently updated spreadsheet data is required.

---

## 🎯 Project Objectives
- Connect securely to a Google Sheets spreadsheet  
- Read and manipulate spreadsheet data dynamically  
- Process and clean data for analysis  
- Present data in an interactive and organized dashboard  
- Enable visual exploration through charts and tables  

---

## 🏗️ System Architecture
1. **Google Sheets** acts as the data source  
2. **Python** handles authentication, data extraction, processing, and visualization  
3. **Streamlit** provides the web-based graphical interface  
4. **Altair** generates interactive data visualizations  

---

## 🧰 Libraries Used

### 🔹 gspread
The `gspread` library is responsible for connecting to and interacting with Google Sheets.  
It allows the application to:
- Access spreadsheets programmatically  
- Read worksheet data  
- Convert spreadsheet content into Python-friendly structures  

This library simplifies communication with the Google Sheets API.

---

### 🔹 oauth2client.service_account
The `oauth2client.service_account` module handles **authentication and authorization** with Google APIs.  
It uses a **Service Account** and a JSON credentials file to:
- Authenticate securely without user interaction  
- Grant controlled access to Google Sheets  
- Ensure data security and reliability  

---

### 🔹 calendar
The `calendar` library is used for **date and time manipulation**.  
In this project, it supports:
- Handling date-related logic  
- Organizing data by days, weeks, or months  
- Supporting time-based filters and views in the dashboard  

---

### 🔹 pandas
`pandas` is the core library for **data manipulation and analysis**.  
It is used to:
- Load spreadsheet data into DataFrames  
- Clean and transform data  
- Filter, group, and aggregate information  
- Prepare datasets for visualization  

---

### 🔹 numpy
`numpy` supports **numerical operations and calculations**.  
It is mainly used for:
- Efficient mathematical operations  
- Handling missing or invalid values  
- Supporting pandas during data processing  

---

### 🔹 altair
`altair` is a **declarative data visualization library**.  
It enables:
- Creation of interactive charts  
- Clear and expressive visualizations  
- Easy integration with pandas DataFrames  

Altair helps transform raw data into meaningful insights.

---

### 🔹 streamlit
`streamlit` is the framework used to build the **graphical user interface (GUI)**.  
It allows:
- Rapid development of web-based dashboards  
- Interactive widgets such as filters, selectors, and buttons  
- Real-time updates of charts and tables  
- Simple deployment without complex frontend development  

---

## 🚀 Application Features
- Secure connection to Google Sheets  
- Automatic data updates  
- Interactive charts and tables  
- User-friendly web interface  
- Responsive and lightweight dashboard  

---

## 📈 Use Cases
- Business performance dashboards  
- Operational and financial reporting  
- Data monitoring from shared spreadsheets  
- Analytics tools for non-technical users  

---

## 🏁 Conclusion
This project demonstrates how Python can be used to transform Google Sheets data into a **professional, interactive dashboard**.  
By combining data processing libraries with visualization and interface tools, the solution provides a scalable and efficient way to explore spreadsheet data in real time.
