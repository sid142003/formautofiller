def generate_review_summary(filled_fields):
    print("\n========== REVIEW SUMMARY ==========\n")
    for f in filled_fields:
        print(f"- {f['label']}: {f['answer']} (confidence: {f['confidence']})")
    print("\n====================================\n")
