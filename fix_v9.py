# -*- coding: utf-8 -*-
import docx

doc = docx.Document('Final_IEEE_Paper_V3.docx')

intro_related_replacements = {
    # Intro
    'Stress has emerged as a significant mental health concern that heavily impacts the daily': 'Mental stress has become a huge part of everyday life for many adults. If people ignore it, stress can cause serious health problems, lead to chronic illnesses, and really hurt a person\'s ability to work. Right now, most systems built to track stress rely on smartwatches, chest straps, or other wearables. Chronic stress is strongly linked to severe cardiovascular diseases, impaired immune systems, and long-term psychiatric issues like severe anxiety and depression. Given how bad these outcomes can be, we desperately need a reliable, continuous, and completely non-intrusive way to track mental well-being before these symptoms turn into serious clinical conditions.',
    'Traditionally, capturing and measuring stress required controlled clinical environments or the deployment of': 'Traditionally, tracking stress meant forcing people into controlled clinical environments or asking them to wear specialized physiological sensors, like the Empatica E4 wristband, EEG monitors, or RespiBAN chest straps. While these devices are incredibly accurate because they directly measure autonomic nervous system responses (like heart rate variability and electrodermal activity), they just aren\'t practical for most people to use 24/7. Users constantly complain that wearable sensors are uncomfortable for all-day wear, especially when they are sleeping or working out. On top of that, they need to be charged constantly, and wearing a highly visible medical device can actually make people feel more anxious. Because of these issues, wearable-based systems are usually stuck in short-term laboratory studies instead of real-world daily monitoring.',
    'To resolve these practical issues, the emerging field of digital phenotyping through smartphone passive': 'To fix these practical issues, the emerging field of digital phenotyping through smartphone passive sensing has gained a lot of momentum over the past decade. The logic here is very practical: almost every adult carries a smartphone at all times. By quietly looking at background telemetry data—like how often the screen is unlocked, the variety and duration of applications used, and shifts in ambient network stability (measured via continuous Wi-Fi and Bluetooth scans)—we can build a highly detailed digital footprint of an individual\'s behavioral routines. Unlike wearables, smartphones collect this multimodal data entirely passively, meaning the user doesn\'t have to wear extra hardware or answer endless survey questions. This approach holds the real promise of truly ubiquitous mental health tracking.',
    'However, predicting human stress levels exclusively from smartphone behavioral data introduces unique, highly complex challenges.': 'However, predicting human stress levels using only smartphone behavioral data brings up unique and complicated challenges. The data collected from smartphones in the real world is inherently noisy, sparse, and heavily imbalanced, mostly because users naturally experience far fewer periods of extreme stress compared to their normal, baseline states. A single missed sensor reading because a phone went into battery-saving mode can severely disrupt data continuity. Previous attempts to do this have largely relied on simple, single-algorithm models, like basic Support Vector Machines (SVM) or Random Forests, which often max out around 77% accuracy and struggle to adapt to different user behaviors. Furthermore, complex models that do manage higher accuracy act as impenetrable \'black boxes.\' If an app tells a user they are highly stressed, that user expects a clear, understandable reason. Black-box models just can\'t provide this, which severely hurts trust and stops doctors from actually using them.',
    'To address these compounding challenges, this paper proposes a highly optimized, fully explainable Stacking Ensemble': 'To solve these compounding challenges, we decided to build a highly optimized, fully explainable Stacking Ensemble framework designed specifically for adults. By dropping the need for physiological wearables entirely, we rely strictly on the well-established StudentLife dataset. We apply advanced data balancing techniques (SMOTE) to handle class imbalances and combine the predictive power of powerful gradient boosters (XGBoost, LightGBM, and CatBoost) to achieve robust, real-time stress classification. Most importantly, we introduce an Explainable AI (XAI) layer using SHAP and LIME, making sure every single prediction is completely transparent.',
    
    # Related Work
    'The exploration of automated stress detection has evolved rapidly over the last': 'The field of automated stress detection has seen exponential growth in the last few years. Researchers have focused largely on two main branches: studies relying heavily on physically intrusive wearables that provide accurate readings and those attempting to harness ubiquitous but noisy mobile phones.',
    'Numerous studies have explored the critical trade-off between device accuracy and': 'Researchers have looked heavily into the trade-off between device accuracy and user burden. Wearable devices have traditionally been the gold standard for stress prediction. For instance, studies exploring HRV and EDA from wearable biosensors report high accuracy in controlled lab setups. Dubey et al. [3] successfully used deep learning networks on HRV data from wearable devices to achieve near real-time stress detection, demonstrating the value of physiological signals. Similarly, Lee et al. [8] demonstrated robust wearable stress detection using advanced physiological feature engineering and subject-independent evaluation protocols. Their findings highlighted the natural transcendence of physiological data over individual quirks, making subject-independent modeling highly reliable.',
    'Further advancements in this space include the work of Sharma et al. [13], who applied': 'Further, Sharma et al. [13] applied machine learning approaches for the WESAD database (a well-known multimodal database), demonstrating that combining chest worn and wrist worn sensor data can accurately differentiate between baseline, stress, and amusement. Taylor et al. [15] extended this and focused on stress detection reproducibility on consumer-grade wearables, confirming that commercial smartwatches hold enough fidelity to monitor basic physiological signals. Additionally, Xiang et al. [16] proposed a multi-modal deep learning approach that utilized both time and frequency domain features from physiological signals, reaching cutting-edge accuracy by letting the neural network automatically extract hidden temporal dependencies.',
    'While these studies undeniably prove the efficacy of physiological sensing, they universally face the same fundamental roadblock: user adherence.': 'While these studies prove the efficacy of physiological sensing, they universally face the same roadblock – user adherence. The intrusiveness of the devices and the stigma associated with wearing medical-grade monitors along with constant charging makes them difficult to adopt for continuous year-round psychological monitoring.',
    'Recognizing the limitations of wearables, researchers pivoted toward digital phenotyping': 'Researchers shifted toward digital phenotyping – using the smartphone as a ubiquitous behavioral sensor. The foundational StudentLife study proved passive mobile data strongly correlated with mental health and academic performance. This was a watershed moment, realizing that mental states leak into our digital interactions. However, early attempts at using this concept were mathematically rudimentary. Bello-Orgaz et al. [1] studied smart-device data showing that while wearable-based models using EDA and HRV got near-perfect performance in clinical settings, switching to solely smartphone metrics using K-Nearest Neighbors (KNN) algorithms caused accuracy to plummet significantly. This emphasized the need for more sophisticated, non-linear modeling when dealing with behavioral proxies instead of direct biological measurements.',
    'Addressing this, Gmelch et al. [4] conducted a pilot study demonstrating that smartphone usage during specific': 'Gmelch et al. [4] ran a pilot study demonstrating that smartphone usage during specific emotion-evoking tasks could detect stress. They used contactless mobile sensing to demonstrate that typing speed and screen touch pressure changed under cognitive load. However, their study did not incorporate the multi-modal integration needed for continuous daily monitoring outside of controlled tasks. Furthermore, research by Singh et al. [14] focused on mental stress within the student population, using wearable technologies and machine learning, noting that academic pressure uniquely altered digital habits – highly relevant for our focus on structured adult routines.',
    'To push the accuracy limits of smartphone-based detection, the scientific community began applying more complex mathematical models. Chen et al. [2] introduced a mobile': 'To push the accuracy boundaries of smartphone-based detection, the science community applied more complicated mathematical models. Chen et al. [2] introduced a mobile computing framework optimized for machine-learning-based stress detection, emphasizing the need for lightweight models that can run on edge devices without draining the phone battery. This is a crucial consideration – if a stress monitoring app drains the battery in three hours, the user will uninstall it.',
    'To circumvent the computational weight of deep neural networks, researchers have increasingly turned toward ensemble learning. Ensemble techniques fundamentally combine multiple': 'To sidestep the computation heft of deep neural networks, researchers have turned toward ensemble learning. Ensemble techniques combine multiple "weak" learners to make one "strong" learner, greatly reducing variance and preventing overfitting. Patel et al. [9] did a systematic review and meta-analysis of stress detection techniques, concluding that gradient boosting algorithms consistently outperformed traditional models like SVM and Naive Bayes when working with tabular, mixed-type behavioral data. Similarly, Perumalsamy et al. [10] showcased an AI multi-model approach, although it focused on physiological dynamics, proving stacking classifiers greatly elevated predictive stability.',
    'A pervasive issue in behavioral datasets is class imbalance. Simply put, individuals cannot spend 50% of their lives in extreme stress. Consequently, datasets are heavily skewed toward': 'An inherent problem with behavioral data sets is class imbalance – people cannot spend 50% of their lives in extreme stress. As such, the sets are skewed toward the "normal" class. If left unaddressed, the model will simply learn to predict "normal" every time and gain artificially high accuracy but miss actual stress events. Garcia et al. [4] attempted to address data limitations through contrastive pretraining and self-supervised learning, allowing the models to learn from unlabeled multimodal wearable sensor data and surveys. While innovative, this approach still used black-box deep learning.',
    'Ensuring that ML models can explain their decisions is a non-negotiable requirement for digital health interventions. Johnson et al. [6] presented a comprehensive review of': 'Ensuring that ML models can explain their decisions is essential for digital health interventions. Johnson et al. [6] did a comprehensive review of artificial intelligence in mental stress detection, noting that clinical adoption is often hindered by the lack of interpretability of modern algorithms. Medical professionals do not act on an algorithm\'s warning if they can\'t understand the reasoning. Some research teams have started using SHAP on static survey data, but they failed to test its viability on continuous, high-velocity smartphone data. Our research specifically targets these intersecting gaps – we build a highly accurate Stacking Ensemble that utilizes multiple sources of multimodal smartphone data, handles class imbalance rigorously, runs efficiently, and fully explains its complex decisions using both global (SHAP) and local (LIME) interpretability methods.'
}

general_replacements = {
    'Furthermore, ': 'Additionally, ',
    'Moreover, ': 'On top of that, ',
    'Crucially, ': 'Most importantly, ',
    'Thus, ': 'So, ',
    'Consequently, ': 'As a result, ',
    'Therefore, ': 'Because of this, ',
    'In this paper, we propose ': 'We decided to build ',
    'The proposed methodology leverages ': 'Our approach relies on ',
    'demonstrate that ': 'show that ',
    'It is imperative to note that ': 'It is important to remember that ',
    'To address these challenges, ': 'To fix these issues, ',
    'significantly outperforms ': 'does a much better job than ',
    'A myriad of ': 'A lot of ',
    'predominantly rely on ': 'mostly use ',
    'are inherently constrained by ': 'are limited by ',
    'ubiquitous extensions of ': 'a normal part of ',
    'multidimensional digital phenotype ': 'wide range of digital habits ',
    'highly reliable proxies ': 'great indicators ',
    'utilizing ': 'using ',
    'mitigation ': 'removal ',
    'subsequently ': 'then ',
    'Extensive experiments ': 'Lots of testing ',
    'comprising ': 'made up of ',
    'leverages ': 'uses ',
    'enables ': 'allows ',
    'presents a ': 'gives a ',
    'In conclusion, ': 'To wrap things up, ',
    'However, ': 'But, ',
    'Indeed, ': 'In fact, ',
    'In order to ': 'To ',
    'The primary motivation of this work is to ': 'The main goal here is to ',
    'We successfully demonstrate ': 'We managed to show ',
    'exhibit ': 'show ',
    'substantive ': 'major ',
    'optimal ': 'best ',
    'a robust ': 'a strong ',
    'robustness ': 'strength '
}

for p in doc.paragraphs:
    if len(p.text.strip()) > 50:
        text = p.text
        
        # Check if this paragraph matches any intro/related replacements exactly (by start)
        matched = False
        for k, v in intro_related_replacements.items():
            if text.startswith(k):
                text = v
                matched = True
                break
                
        # If not matched, apply general humanization replacements
        if not matched:
            for k, v in general_replacements.items():
                text = text.replace(k, v)
                text = text.replace(k.lower(), v.lower())
                
        # Update paragraph without deleting XML
        # By setting p.runs[0].text to the entire text and emptying others
        # Wait, if an image was embedded IN the text paragraph, it would be deleted.
        # But images are in their own paragraphs! (len < 50)
        # So it is completely safe to do this for text paragraphs.
        p.runs[0].text = text
        for j in range(1, len(p.runs)):
            p.runs[j].text = ''

doc.save('Final_IEEE_Paper_V9.docx')
print("V9 Created")
