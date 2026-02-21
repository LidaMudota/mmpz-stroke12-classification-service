Контекст
По данным Всемирной организации здравоохранения (ВОЗ) инсульт является второй ведущей причиной смерти в мире, на него приходится примерно 11% от общего числа смертей.
Этот набор данных используется для прогнозирования вероятности инсульта у пациента на основе входных параметров, таких как пол, возраст, различные заболевания и статус курения. Каждая строка данных содержит соответствующую информацию о пациенте.

Информация об атрибутах
1) id: уникальный идентификатор
2) пол: «Мужской», «Женский» или «Другой»
3) возраст: возраст пациента
4) гипертония: 0, если у пациента нет гипертонии, 1, если у пациента гипертония
5 ) heart_disease: 0, если у пациента нет сердечных заболеваний, 1, если у пациента сердечное заболевание
6) ever_married: «Нет» или «Да»
7) work_type: «children», «Govt_jov», «Never_worked», «Частный» или «Самозанятый»
8)
Тип проживания: «Сельский» или «Городской» 9) avg_gluosis_level: средний уровень глюкозы в крови
10) bmi: индекс массы тела
11) Smoking_status: «ранее курил», «никогда не курил», "курит"или «Неизвестно» *
12) инсульт: 1, если у пациента был инсульт, или 0, если нет
* Примечание. «Неизвестно» в состоянии Smoking_status означает, что информация об этом пациенте недоступна.


Context
According to the World Health Organization (WHO) stroke is the 2nd leading cause of death globally, responsible for approximately 11% of total deaths.
This dataset is used to predict whether a patient is likely to get stroke based on the input parameters like gender, age, various diseases, and smoking status. Each row in the data provides relavant information about the patient.

Attribute Information
1) id: unique identifier
2) gender: "Male", "Female" or "Other"
3) age: age of the patient
4) hypertension: 0 if the patient doesn't have hypertension, 1 if the patient has hypertension
5) heart_disease: 0 if the patient doesn't have any heart diseases, 1 if the patient has a heart disease
6) ever_married: "No" or "Yes"
7) work_type: "children", "Govt_jov", "Never_worked", "Private" or "Self-employed"
8) Residence_type: "Rural" or "Urban"
9) avg_glucose_level: average glucose level in blood
10) bmi: body mass index
11) smoking_status: "formerly smoked", "never smoked", "smokes" or "Unknown"*
12) stroke: 1 if the patient had a stroke or 0 if not
*Note: "Unknown" in smoking_status means that the information is unavailable for this patient