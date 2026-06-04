import os
import sys

# Ensure the root is in the path to import src modules
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

def main():
    print("="*60)
    print("      INITIALIZING DATA SCIENCE & ANALYSIS PORTFOLIO BUILDER")
    print("="*60)

    # Step 1: Create directories
    base_dir = "d:/Data_Analysis_Portfolio"
    dirs = [
        "src",
        "datasets",
        "visualizations",
        "reports",
        "presentation",
        "docs",
        "dashboard",
        "project1_sales_analysis/datasets",
        "project1_sales_analysis/visualizations",
        "project2_healthcare_analysis/datasets",
        "project2_healthcare_analysis/visualizations",
        "project3_sports_analytics/datasets",
        "project3_sports_analytics/visualizations",
        "project4_financial_analysis/datasets",
        "project4_financial_analysis/visualizations",
        "project5_ecommerce_analytics/datasets",
        "project5_ecommerce_analytics/visualizations"
    ]
    
    print("\n[1/6] Creating Portfolio Folder Architecture...")
    for d in dirs:
        path = os.path.join(base_dir, d)
        os.makedirs(path, exist_ok=True)
    print("Folder architecture created successfully.")

    # Import dependencies
    try:
        from src.data_simulator import DataSimulator
        from src.analysis_engine import AnalysisEngine
        from src.report_generator import ReportGenerator
        from src.notebook_generator import NotebookGenerator
    except ImportError as e:
        print(f"Error importing modules: {e}")
        sys.exit(1)

    # Step 2: Initialize simulation
    print("\n[2/6] Generating High-Fidelity Domain Datasets...")
    sim = DataSimulator(seed=42)
    
    print("- Generating Retail Sales data (20,000 records)...")
    sales_df = sim.generate_sales_data(20000)
    
    print("- Generating Healthcare Patient clinical records (15,000 records)...")
    healthcare_df = sim.generate_healthcare_data(15000)
    
    print("- Generating Football Match analytics (2,500 player matches)...")
    sports_df = sim.generate_sports_data(2500)
    
    print("- Generating Financial Market price history (1,000 days)...")
    financial_df = sim.generate_financial_data(1000)
    
    print("- Generating E-commerce clickstream sessions (20,000 sessions)...")
    ecommerce_df = sim.generate_ecommerce_data(20000)
    
    print("Dataset generation completed.")

    # Step 3: Run analysis engine & save plots
    print("\n[3/6] Running Analysis Engine, ML, and Visualizations...")
    engine = AnalysisEngine(base_dir)
    
    sales_results = engine.run_sales_analysis(sales_df)
    healthcare_results = engine.run_healthcare_analysis(healthcare_df)
    sports_results = engine.run_sports_analysis(sports_df)
    financial_results = engine.run_financial_analysis(financial_df)
    ecommerce_results = engine.run_ecommerce_analysis(ecommerce_df)
    
    print("Consolidating datasets and generated charts into parent folders...")
    engine.generate_consolidated_assets()
    print("Analysis engine tasks finished.")

    # Step 4: Run report generator (PDF & MD)
    print("\n[4/6] Generating Professional Executive Reports (PDF & MD)...")
    rg = ReportGenerator(base_dir)
    
    rg.create_sales_report(sales_results)
    rg.create_healthcare_report(healthcare_results)
    rg.create_sports_report(sports_results)
    rg.create_financial_report(financial_results)
    rg.create_ecommerce_report(ecommerce_results)
    
    # Master executive report
    all_data = {
        'sales': sales_results,
        'healthcare': healthcare_results,
        'sports': sports_results,
        'finance': financial_results,
        'ecommerce': ecommerce_results
    }
    rg.create_executive_summary_report(all_data)
    
    # Copy all reports to root reports folder
    rg.copy_reports_to_root()
    print("Reports generated successfully.")

    # Step 5: Run notebook generator (.ipynb)
    print("\n[5/6] Programmatically Building Portfolio Notebooks (.ipynb)...")
    ng = NotebookGenerator(base_dir)
    
    ng.generate_sales_notebook()
    ng.generate_healthcare_notebook()
    ng.generate_sports_notebook()
    ng.generate_financial_notebook()
    ng.generate_ecommerce_notebook()
    ng.generate_master_summary_notebook()
    print("All Jupyter Notebooks successfully compiled.")

    # Step 6: Final Verification Check
    print("\n[6/6] Executing Final Verification Check...")
    verification_passed = True
    
    # Verify Notebooks exist
    notebooks = [
        "portfolio_summary.ipynb",
        "project1_sales_analysis/analysis.ipynb",
        "project2_healthcare_analysis/analysis.ipynb",
        "project3_sports_analytics/analysis.ipynb",
        "project4_financial_analysis/analysis.ipynb",
        "project5_ecommerce_analytics/analysis.ipynb"
    ]
    for nb in notebooks:
        if not os.path.exists(os.path.join(base_dir, nb)):
            print(f"[ERROR] Missing Notebook: {nb}")
            verification_passed = False
            
    # Verify Reports exist
    reports = [
        "executive_summary.pdf",
        "executive_summary.md",
        "reports/executive_summary.pdf",
        "project1_sales_analysis/report.pdf",
        "project2_healthcare_analysis/report.pdf",
        "project3_sports_analytics/report.pdf",
        "project4_financial_analysis/report.pdf",
        "project5_ecommerce_analytics/report.pdf"
    ]
    for r in reports:
        if not os.path.exists(os.path.join(base_dir, r)):
            print(f"[ERROR] Missing Report: {r}")
            verification_passed = False
            
    # Count generated charts
    viz_dir = os.path.join(base_dir, "visualizations")
    pngs = [f for f in os.listdir(viz_dir) if f.endswith('.png')]
    print(f"Total visualizations successfully created: {len(pngs)} (Goal: 20+)")
    if len(pngs) < 20:
        print("[ERROR] Visualization count is below target!")
        verification_passed = False
        
    if verification_passed:
        print("\n" + "="*50)
        print("SUCCESS! PORTFOLIO BUILD COMPLETED & FULLY VERIFIED")
        print("="*50 + "\n")
    else:
        print("\n[WARNING] Portfolio build finished with missing components.\n")

if __name__ == "__main__":
    main()
