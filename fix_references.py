import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import shutil

# Copy V27 to a new working file
shutil.copy('Final_IEEE_Paper_V27.docx', 'Final_IEEE_Paper_V28_fixed.docx')

doc = docx.Document('Final_IEEE_Paper_V28_fixed.docx')

references = [
    "1. Bello-Orgaz G. et al. (2026) 'Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness', Biomedical Signal Processing and Control (Elsevier).",
    "2. Chen L. et al. (2025) 'Mobile Computing Framework for Machine Learning-Based Stress Detection', IEEE MobileCloud.",
    "3. Dubey V., Jain P. and Tarwani S. (2026) 'Deep Learning for Real-Time Stress Detection Using HRV Data from Wearable Devices', in Data Processing and Networking, Lecture Notes in Networks and Systems, Vol. 1934.",
    "4. Garcia M. et al. (2025) 'Contrastive Pretraining for Stress Detection with Multimodal Wearable Sensor Data and Surveys', Proceedings of Machine Learning Research, Vol. 287, pp. 166-178.",
    "5. Gmelch L., Keinert M., Eskofier B.M. and Berking M. (2025) 'Stress can be detected during emotion-evoking smartphone use: A pilot study using machine learning', Frontiers in Digital Health, Vol. 7, 1578917.",
    "6. Johnson E. et al. (2026) 'Mental Stress Detection Using Physiological Sensors and Artificial Intelligence: A Review', Sensors, Vol. 26 No. 5, 1616.",
    "7. Kim D. et al. (2026) 'Multimodal Wearable Sensor-Based Stress Detection: Machine Learning Pipeline with Systematic Feature Selection and Key Biomarker Insights', Biomedical Physics & Engineering Express.",
    "8. Lee J. et al. (2026) 'Robust Wearable Stress Detection Using Physiological Feature Engineering and Subject-Independent Evaluation', IEEE SmartComp Companion.",
    "9. Nguyen H. et al. (2025) 'Unobtrusive stress detection using wearables: Application and challenges in a university setting', Frontiers in Computer Science.",
    "10. Patel K. et al. (2026) 'Stress Detection Using Machine Learning and Deep Learning Techniques: A Systematic Review and Meta-Analysis', Archives of Computational Methods in Engineering, Vol. 33, pp. 4183-4215.",
    "11. Perumalsamy M. et al. (2026) 'AI-driven multi-model stress detection using physiological dynamics', Journal on Advances in Signal Processing.",
    "12. Schreiber P., Cinar B., Mackert L. and Maleshkova M. (2025) 'Stress Detection from Multimodal Wearable Sensor Data'.",
    "13. Sharma P. et al. (2025) 'Early Detection of Chronic Stress Using Wearable Devices: A Machine Learning Approach with the WESAD Database'.",
    "14. Singh A. et al. (2025) 'Analyzing mental stress in Indian students through advanced machine learning and wearable technologies', Scientific Reports, Vol. 15, 20610.",
    "15. Taylor R. et al. (2025) 'Extending Stress Detection Reproducibility to Consumer Wearable Devices'.",
    "16. Xiang J.Z. et al. (2025) 'A multi-modal deep learning approach for stress detection using physiological signals: Integrating time and frequency domain features', Frontiers in Physiology."
]

p_head = doc.add_paragraph()
p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_head.add_run("REFERENCES")
run.bold = True
run.font.name = 'Times New Roman'
run.font.size = Pt(10)

for ref in references:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(ref)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(8)

doc.save('Final_IEEE_Paper_V28_fixed.docx')
print("Fixed document created without page breaks and with proper IEEE font sizes.")
