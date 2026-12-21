# Unit I - Basic Concepts of Income Tax
## Topic 1: Previous Year and Assessment Year

### 1. Simple Explanation (English)
Under the Indian Income Tax Act, 1961:
- **Previous Year (Section 3):** The financial year (1st April to 31st March) in which you **earn** income.
- **Assessment Year (Section 2(9)):** The financial year immediately following the previous year in which that income is **examined, calculated, and taxed**.

### 2. Bengali Explanation (বাংলায় সহজ ব্যাখ্যা)
> যে আর্থিক বছরে (১লা এপ্রিল থেকে ৩১শে মার্চ) আপনি আয় উপার্জন করেন তাকে **Previous Year (পূর্ববর্তী বছর)** বলে, আর যে বছরে সেই আয়ের ওপর হিসাব করে ট্যাক্স দিতে হয় বা মূল্যায়ন করা হয় তাকে **Assessment Year (মূল্যায়ন বছর)** বলে। যেমন: ২০২৫-২৬ সালের আয় ২০২৫-২৬ আর্থিক বছরে অর্জিত হয়ে ২০২৬-২৭ আর্থিক বছরে করের আওতায় আসবে।

### 3. Exam-Ready Answer (B.Com Examination)
**Q: Define Previous Year and Assessment Year under the Income Tax Act, 1961.**
- **Assessment Year [Sec 2(9)]:** A period of 12 months starting from 1st April and ending on 31st March. Income earned in the previous year is assessed in this year.
- **Previous Year [Sec 3]:** The financial year immediately preceding the assessment year. It is the financial year in which income is earned.
- **General Rule:** Income of a previous year is assessed in the immediately following assessment year.
- **Exceptions:** Non-residents leaving India, discontinued business, persons transferring assets to avoid tax.

### 4. Imaginary Numerical Example & Step-by-Step Calculation
- **Taxpayer:** Mr. Rajesh (Varanasi)
- **Salary Income Earned:** ₹6,00,000 between 1st April 2025 and 31st March 2026.
- **Step 1:** Earning Period = 1st April 2025 to 31st March 2026 $\rightarrow$ **Previous Year: 2025–26**.
- **Step 2:** Tax Assessment Period = 1st April 2026 to 31st March 2027 $\rightarrow$ **Assessment Year: 2026–27**.

### 5. Python Implementation
```python
def calculate_assessment_year(py_start_year):
    py_end_year = py_start_year + 1
    ay_start_year = py_end_year
    ay_end_year = ay_start_year + 1
    
    previous_year = f"{py_start_year}-{str(py_end_year)[-2:]}"
    assessment_year = f"{ay_start_year}-{str(ay_end_year)[-2:]}"
    return previous_year, assessment_year

py, ay = calculate_assessment_year(2025)
print(f"Previous Year: {py}")
print(f"Assessment Year: {ay}")
```

### 6. Practice Exercise
*If a taxpayer earns rental income from 1st June 2025 to 31st March 2026, state their Previous Year and Assessment Year.*
