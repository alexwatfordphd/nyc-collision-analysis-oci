# Demo: NYC Traffic Collision Analysis with OCI Autonomous AI Database

**Analyzing real-world data to identify traffic safety patterns using an Autonomous AI Database from Oracle Cloud Infrastructure.**

---

## What This Project Does

This hands-on lab analyzes **100,000+ NYC traffic collision records from 2024** to identify safety patterns, high-risk vehicle types, and temporal trends that inform city policy. It demonstrates how Oracle Cloud Infrastructure's serverless autonomous database makes large-scale civic data analysis accessible—without the complexity of managing database infrastructure.

**The challenge:** When I worked with government agencies, I saw how data-driven insights directly informed policy decisions. I also saw just how hard it is to make analytics happen when data is scattered across Excel files and inconsistently maintained. 

**The solution:** This lab shows how a dedicated cloud database resolves these problems. If you have enormous datasets Excel can't handle, need to control who has read/write access, and don't want the hassle of maintaining database infrastructure, this approach might fit your needs.

---

## Technologies

- **Oracle Autonomous Database** - Serverless, self-managing database with auto-scaling
- **Terraform** - Infrastructure as Code for repeatable provisioning
- **Python** (python-oracledb, pandas) - Modern database connectivity without Oracle Client
- **NYC Open Data** - 100,000+ real collision records from 2024

---

## What You'll Build

By following this lab, you'll:

✅ **Provision serverless cloud infrastructure** with Terraform (repeatable, version-controlled)  
✅ **Load 100,000+ collision records** from NYC Open Data into Oracle Database  
✅ **Run analytical SQL queries** to identify patterns in vehicle types, time of day, and demographics  
✅ **Apply production practices** - credential management, error handling, database indexing  

**Duration:** 60-90 minutes | **Level:** Beginner to intermediate

---

## Architecture

```
NYC Open Data (100K+ rows) 
    ↓
  Python Script (load_data.py)
    ↓
  Oracle Autonomous Database (Terraform-provisioned)
    ↓
  SQL Analysis (analyze_data.py)
    ↓
  Traffic Safety Insights
```

**Key Design Choice:** Using Terraform ensures anyone can provision the same infrastructure with ease. 

---

## Getting Started

**📖 [Complete Step-by-Step Instructions →](docs/complete-lab-instructions.md)**

The full lab guide includes:
- Detailed prerequisites and setup
- Terraform configuration walkthrough
- Data loading with error handling
- Analytical SQL queries explained
- Troubleshooting common issues
- Extension ideas for further learning

**Prerequisites:**
- Oracle Cloud Infrastructure (OCI) Free Tier account
- Python 3.9+ installed
- Terraform 1.0+ installed
- Basic SQL knowledge
- 60-90 minutes of focused time

---

## Project Structure

```
nyc-collision-analysis-oci/
├── terraform/              # Infrastructure as Code
│   ├── main.tf            # Autonomous Database provisioning
│   ├── variables.tf       # Configuration inputs
│   └── outputs.tf         # Connection details
├── scripts/
│   ├── load_data.py       # Data loading with validation
│   ├── analyze_data.py    # SQL-based analysis
│   └── requirements.txt   # Python dependencies
├── data/
│   └── sample_collisions.csv  # 100K+ NYC collision records (2024)
└── docs/
    └── complete-lab-instructions.md  # Full technical guide
```

---

## What Makes This Lab Different

Most cloud demos use toy data or generic examples. This lab is different:

### ✅ Real Civic Data with Policy Impact
Uses actual NYC collision data (100,000+ records from 2024) filtered for moving-traffic incidents involving passenger vehicles. The insights derived—which vehicle types, times of day, and demographics are most collision-prone—can directly inform city traffic safety initiatives.

### ✅ Instructional Quality over Technical Complexity
Built from a learner's perspective (I was learning OCI while creating this). The lab includes:
- Clear learning objectives for each section
- Troubleshooting guidance for common errors
- Explanations of *why*, not just *how*
- Verification checkpoints throughout

### ✅ Production-Ready Patterns
Demonstrates practices I adopted from data engineering work:
- Environment variables for credentials (never hardcoded)
- Error handling with informative messages
- Database indexes on frequently-queried columns
- Modular, well-commented code


---

## About the Data

**Source:** NYC Open Data Portal  
**Dataset:** Motor Vehicle Collisions - Vehicles  
**URL:** https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Vehicles/bm4k-52h4  
**Date Range:** January 1, 2024 - December 31, 2024  
**Records:** 100,000+ collision records  
**License:** Public Domain  

**Filtering applied:** Data were filtered to focus on moving-traffic collisions involving passenger vehicles with one or more occupant(s) during the 2024 calendar year, using NYC Open Data's filtering tools.

---

## About This Project

**Author: J. Alexander Watford, PhD**

I'm a research consultant and data analyst transitioning into cloud engineering and technical education. I specialize in translating complex technical concepts into clear, actionable guidance for diverse audiences. Currently building my cloud computing skillset! 

Toolkit: Python, R, Qualtrics, R, SPSS, SQL, Tableau, Oracle Cloud Infrastructure, Excel

**Why I built this lab:**

1. **To demonstrate technical education skills** - Creating clear, accessible content for diverse learners is what I do best
2. **To show rapid cloud learning** - I earned my OCI Foundations certification (which I earned in less than a week) while building this project
3. **To apply real-world experience** - Government data analysis isn't just my past work—it's the use case driving this lab

**What I learned building this:** Oracle's serverless database approach is elegant for analytics workloads, Terraform is a powerful tool for reproducible infrastructure jobs, and good documentation takes longer than the code itself—but it's the documentation that creates value for learners.

### Connect

- 📧 **Email:** alexwatfordphd@gmail.com
- 💼 **LinkedIn:** [linkedin.com/in/jon-alexander-watford-phd-b771439a/](https://www.linkedin.com/in/jon-alexander-watford-phd-b771439a/)
- 💻 **GitHub:** [github.com/alexwatfordphd](https://github.com/alexwatfordphd)

---

## Feedback Welcome

If you complete this lab, I'd love to hear what worked and what could be clearer. Open an issue or reach out directly—I'm building this skillset and your input helps me improve.

---

## License

MIT License - Feel free to use this lab for learning, teaching, or adapting to your own use cases.

---

**Built for Oracle Labs & Experiences application** | November 2024  
*Demonstrating cloud engineering, data analysis, and technical education capabilities*


*This lab demonstrates cloud infrastructure provisioning (creation of Autonomous AI Database), data analysis, and technical education skills.*
https://www.linkedin.com/in/jon-alexander-watford-phd-b771439a/