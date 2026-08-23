"""
Campaign ROI Analyzer
======================
Complete pipeline: data → ROI analysis → performance prediction → budget optimization.

Usage:
    python main.py
"""

import os, sys
sys.path.insert(0, os.path.dirname(__file__))
os.makedirs("outputs", exist_ok=True)

def main():
    print("\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║     💰 CAMPAIGN ROI ANALYZER                         ║")
    print("║     Analyze · Predict · Optimize                      ║")
    print("╚════════════════════════════════════════════════════════╝")
    
    if not os.path.exists("data/campaigns.csv"):
        print("\n📦 Generating campaign data...\n")
        exec(open("data/generate_data.py").read())
    
    print("\n")
    from src.roi_analysis import run_roi_analysis
    campaigns, summary = run_roi_analysis()
    
    print("\n")
    from src.campaign_predictor import run_prediction
    scored, results = run_prediction()
    
    print("\n\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║  📂 OUTPUT FILES GENERATED                            ║")
    print("╠════════════════════════════════════════════════════════╣")
    print("║                                                        ║")
    print("║  📊 outputs/channel_roi.png                            ║")
    print("║  📊 outputs/objective_performance.png                  ║")
    print("║  📊 outputs/creative_performance.png                   ║")
    print("║  📊 outputs/spend_timeline.png                         ║")
    print("║  📊 outputs/prediction_analysis.png                    ║")
    print("║  📋 outputs/scored_campaigns.csv                       ║")
    print("║                                                        ║")
    print("╚════════════════════════════════════════════════════════╝")

if __name__ == "__main__":
    main()
