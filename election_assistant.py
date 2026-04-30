diff --git a/election_assistant.py b/election_assistant.py
new file mode 100644
index 0000000000000000000000000000000000000000..ae40eae1c492ec7d59ea3214f2acc6c5eff6d4fe
--- /dev/null
+++ b/election_assistant.py
@@ -0,0 +1,222 @@
+#!/usr/bin/env python3
+"""
+Election Process Education Assistant
+Interactive CLI assistant that explains election processes, timelines,
+and steps in an easy-to-follow format.
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass
+from datetime import datetime
+from typing import Dict, List
+
+
+@dataclass
+class UserContext:
+    country: str = ""
+    election_type: str = ""
+    role: str = "voter"  # voter | candidate | observer
+
+
+class ElectionEducationAssistant:
+    def __init__(self) -> None:
+        self.context = UserContext()
+        self.core_steps: List[Dict[str, str]] = [
+            {
+                "stage": "1) Election Announcement",
+                "what_happens": "Election authority announces election date(s), rules, and key deadlines.",
+                "why_it_matters": "Starts the official timeline and informs all stakeholders.",
+                "typical_time": "Weeks to months before voting day",
+            },
+            {
+                "stage": "2) Voter Registration & Roll Updates",
+                "what_happens": "Eligible citizens register or update address/details.",
+                "why_it_matters": "Only registered voters can cast valid ballots.",
+                "typical_time": "Usually closes days/weeks before voting",
+            },
+            {
+                "stage": "3) Candidate Nomination",
+                "what_happens": "Candidates file nominations and required documents.",
+                "why_it_matters": "Defines who appears on the ballot.",
+                "typical_time": "After announcement, before campaign peak",
+            },
+            {
+                "stage": "4) Scrutiny & Final Candidate List",
+                "what_happens": "Election body verifies candidate eligibility; withdrawals may occur.",
+                "why_it_matters": "Ensures legal compliance and transparent final ballot.",
+                "typical_time": "Short period after nominations",
+            },
+            {
+                "stage": "5) Campaign Period",
+                "what_happens": "Parties/candidates present agendas, hold rallies, and debate.",
+                "why_it_matters": "Voters compare choices and make informed decisions.",
+                "typical_time": "Several weeks",
+            },
+            {
+                "stage": "6) Polling Day / Voting Window",
+                "what_happens": "Voters cast ballots in-person, by mail, or early voting (depends on country).",
+                "why_it_matters": "Core democratic participation step.",
+                "typical_time": "Single day or multi-day window",
+            },
+            {
+                "stage": "7) Counting & Verification",
+                "what_happens": "Ballots are counted, verified, and reconciled.",
+                "why_it_matters": "Protects accuracy, integrity, and confidence.",
+                "typical_time": "Hours to days",
+            },
+            {
+                "stage": "8) Results & Certification",
+                "what_happens": "Preliminary results are announced; final outcomes certified after checks.",
+                "why_it_matters": "Converts votes into official winners.",
+                "typical_time": "Days to weeks after voting",
+            },
+            {
+                "stage": "9) Government Formation / Swearing-in",
+                "what_happens": "Winners assume office; coalition/government may be formed.",
+                "why_it_matters": "Completes peaceful transfer/continuation of power.",
+                "typical_time": "After certification",
+            },
+        ]
+
+    def intro(self) -> None:
+        print("\n🗳️  Welcome to Election Process Education Assistant")
+        print("I help you understand election timelines and steps in a simple, interactive way.\n")
+
+    def capture_context(self) -> None:
+        country = input("Country (optional, press Enter to skip): ").strip()
+        election_type = input("Election type (e.g., national/parliamentary/local): ").strip()
+        role = input("Your role (voter/candidate/observer) [voter]: ").strip().lower() or "voter"
+
+        if role not in {"voter", "candidate", "observer"}:
+            role = "voter"
+
+        self.context = UserContext(country=country, election_type=election_type, role=role)
+
+    def show_menu(self) -> None:
+        print("\nChoose an option:")
+        print("1. Explain complete election timeline")
+        print("2. Show my personalized checklist")
+        print("3. Quick glossary")
+        print("4. Ask a question")
+        print("5. Exit")
+
+    def timeline(self) -> None:
+        print("\n📅 Election Timeline (General)")
+        for step in self.core_steps:
+            print(f"\n{step['stage']}")
+            print(f"   • What happens: {step['what_happens']}")
+            print(f"   • Why it matters: {step['why_it_matters']}")
+            print(f"   • Typical time: {step['typical_time']}")
+
+    def personalized_checklist(self) -> None:
+        role = self.context.role
+        print(f"\n✅ Personalized Checklist for: {role.title()}")
+
+        common = [
+            "Track official election authority announcements.",
+            "Save key dates: registration deadline, voting date, result date.",
+            "Verify information using official sources only.",
+        ]
+
+        voter_items = [
+            "Confirm voter registration status.",
+            "Check polling booth/location and required ID.",
+            "Review candidate manifestos before voting.",
+            "Plan travel/time to vote early and avoid rush.",
+        ]
+
+        candidate_items = [
+            "File nomination and compliance documents before deadlines.",
+            "Understand campaign finance and conduct rules.",
+            "Prepare booth agents/volunteers and legal observers.",
+            "Set up transparent communication for supporters.",
+        ]
+
+        observer_items = [
+            "Understand observer accreditation process.",
+            "Review polling station observation protocols.",
+            "Document incidents with timestamps and evidence.",
+            "Report findings neutrally through official channels.",
+        ]
+
+        print("\nCommon Steps:")
+        for item in common:
+            print(f" - {item}")
+
+        print("\nRole-specific Steps:")
+        selected = voter_items if role == "voter" else candidate_items if role == "candidate" else observer_items
+        for item in selected:
+            print(f" - {item}")
+
+    def glossary(self) -> None:
+        terms = {
+            "Constituency": "A geographic area represented by an elected official.",
+            "Manifesto": "A public declaration of policies and promises by a party/candidate.",
+            "Nomination": "Formal process of becoming an approved election candidate.",
+            "Booth": "Polling place where votes are cast.",
+            "Certification": "Official confirmation of final election results.",
+            "Turnout": "Percentage of eligible voters who actually voted.",
+        }
+        print("\n📘 Quick Glossary")
+        for term, meaning in terms.items():
+            print(f" - {term}: {meaning}")
+
+    def ask_question(self) -> None:
+        question = input("\nAsk your election process question: ").strip().lower()
+        if not question:
+            print("Please type a question.")
+            return
+
+        # Simple intent routing for deterministic, hackathon-friendly behavior
+        if "register" in question:
+            print("\nMost election systems require registration before a deadline.")
+            print("Check your election authority portal for status and correction windows.")
+        elif "id" in question or "document" in question:
+            print("\nAccepted identification varies by jurisdiction.")
+            print("Always confirm valid ID list from your official election authority.")
+        elif "count" in question or "result" in question:
+            print("\nResults are often released in phases: preliminary count, verification, then certification.")
+            print("Final certified results may take longer than media projections.")
+        elif "mail" in question or "early voting" in question:
+            print("\nMail/early voting rules differ by location and election type.")
+            print("Check application windows, ballot return deadlines, and signature rules.")
+        else:
+            print("\nGreat question. Here is a reliable approach:")
+            print("1) Find your official election authority website")
+            print("2) Locate election calendar and voter services")
+            print("3) Verify deadlines and required documents")
+            print("4) Cross-check with local notices/help centers")
+
+    def run(self) -> None:
+        self.intro()
+        self.capture_context()
+
+        if self.context.country or self.context.election_type:
+            print("\nContext saved:")
+            print(f" - Country: {self.context.country or 'Not provided'}")
+            print(f" - Election Type: {self.context.election_type or 'Not provided'}")
+            print(f" - Role: {self.context.role}")
+            print(f" - Session started: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
+
+        while True:
+            self.show_menu()
+            choice = input("\nEnter choice (1-5): ").strip()
+
+            if choice == "1":
+                self.timeline()
+            elif choice == "2":
+                self.personalized_checklist()
+            elif choice == "3":
+                self.glossary()
+            elif choice == "4":
+                self.ask_question()
+            elif choice == "5":
+                print("\nThank you for using Election Process Education Assistant. Stay informed and vote responsibly! 👋")
+                break
+            else:
+                print("Invalid choice. Please enter a number from 1 to 5.")
+
+
+if __name__ == "__main__":
+    ElectionEducationAssistant().run()
