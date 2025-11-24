Modern Doctor– PROJECT REPORT


 
1. Introduction 
The Disease Detector is a rule-based symptom analysis system designed to identify the most likely disease based on user-provided symptoms. It uses predefined symptom–disease mappings to compute match scores and suggest possible conditions along with recommended medicines and diagnostic tests. 
2. Problem Statement
 People often struggle to understand possible medical conditions based on their symptoms. Consulting a doctor for every minor discomfort may not be feasible. An automated system that provides preliminary disease predictions can help users make informed decisions and seek medical attention when needed. 
3. Functional Requirements 
• Users can enter multiple symptoms. 
• System compares symptoms with predefined disease lists. 
• System calculates match scores. 
• Displays top disease predictions. 
• Suggests medicines and diagnostic tests. 
• Generates a prescription-style summary. 
4. Non-Functional Requirements
• Usability – Easy-to-use text interface. 
• Reliability – Consistent prediction based on rules. 
• Maintainability – Symptoms and diseases stored in structured dictionaries. 
• Performance – Instant response time due to simple rule matching. 
5. System Architecture 
The system follows a simple layered structure: 
• Input Layer – User enters symptoms. 
• Processing Layer – Rule-based matching engine computes similarity. 
• Output Layer – Displays predicted diseases and suggested actions. 
6. Design Decisions & Rationale 
A rule-based system was chosen instead of a machine learning model because: 
• Dataset collection was not feasible. 
• Rule-based matching gives predictable, transparent results. 
• Simpler implementation for academic scope. The system uses Python for ease of prototyping and readability. 
7. Implementation Details 
The project includes: 
• Symptom normalization function. 
• Predefined dictionary of diseases with associated symptoms. 
• Score calculation to rank diseases. 
• Text-based prescription generator. 
• Modular functions for input, processing, and output. 
8. Results / Screenshots Description 
The system correctly predicts likely diseases such as Common Cold, Influenza, Malaria, Dengue, Typhoid, etc. Based on sample inputs, the system prints: 
• Possible diseases 
• Suggested medicines 
• Suggested diagnostic tests • Prescription header containing patient information 
9. Testing Approach 
Testing included: 
• Unit testing individual functions. 
• Symptom input validation. 
• Matching logic validation. 
• Boundary testing with rare symptoms. 
• Performance testing with maximum symptom inputs. 
10. Challenges Faced 
• Managing many symptoms and mapping them correctly. 
• Handling typos and inconsistent user inputs. 
• Avoiding over-prediction when symptoms overlap. 
• Creating a readable prescription-style output. 11. Learnings & Key Takeaways 
• Improved understanding of rule-based systems. 
• Learned the importance of clean code structuring. 
• Understood how to design scalable symptom–disease mappings. 
• Gained practice in Python input handling and data structures. 
11. Future Enhancements 
• Add machine learning–based prediction. 
• Use a medical dataset for more accuracy. 
• Add natural language symptom processing. 
• Build a GUI or mobile app interface. 
• Add cloud-based storage and analytics. 
12. References 
• Python Documentation 
• Online medical symptom resources 
• VIT Project Guidelines PDF 
• Instructor-provided examples and materials 
