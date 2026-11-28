# Từ điển dữ liệu BRFSS 2024

Nhãn tiếng Anh lấy từ Codebook và Excel trong [references](references/). Các trường chưa xác định được thang đo được đánh dấu để tra cứu thêm. Xem [CSV đầy đủ](../results/tables/01_data_understanding/data_dictionary.csv) và [bảng mã](../results/tables/01_data_understanding/codebook_values.csv).

## Tổng quan 301 thuộc tính

| variable | dtype | kind | codebook_label | excel_label |
| --- | --- | --- | --- | --- |
| _STATE | float64 | Định danh | State FIPS Code | State FIPS Code |
| FMONTH | float64 | Kỹ thuật khảo sát | File Month | File Month |
| IDATE | str | Kỹ thuật khảo sát | Interview Date | Interview Date |
| IMONTH | str | Kỹ thuật khảo sát | Interview Month | Interview Month |
| IDAY | str | Kỹ thuật khảo sát | Interview Day | Interview Day |
| IYEAR | str | Kỹ thuật khảo sát | Interview Year | Interview Year |
| DISPCODE | float64 | Kỹ thuật khảo sát | Final Disposition | Final Disposition |
| SEQNO | str | Định danh | Annual Sequence Number | Annual Sequence Number |
| _PSU | float64 | Định danh | Primary Sampling Unit | Primary Sampling Unit |
| CTELENM1 | float64 | Kỹ thuật khảo sát | Correct telephone number? | Correct telephone number? |
| PVTRESD1 | float64 | Kỹ thuật khảo sát | Private Residence? | Private Residence? |
| COLGHOUS | float64 | Kỹ thuật khảo sát | Do you live in college housing? | Do you live in college housing? |
| STATERE1 | float64 | Kỹ thuật khảo sát | Resident of State | Resident of State |
| CELPHON1 | float64 | Kỹ thuật khảo sát | Cellular Telephone | Cellular Telephone |
| LADULT1 | float64 | Kỹ thuật khảo sát | Are you 18 years of age or older? | Are you 18 years of age or older? |
| NUMADULT | float64 | Kỹ thuật khảo sát | Number of Adults in Household | Number of Adults in Household |
| RESPSLC1 | float64 | Kỹ thuật khảo sát | Respondent selection | Respondent selection |
| LANDSEX3 | float64 | Kỹ thuật khảo sát | Are you male or female? | Are you male or female? |
| SAFETIME | float64 | Kỹ thuật khảo sát | Safe time to talk | Safe time to talk |
| CTELNUM1 | float64 | Kỹ thuật khảo sát | Correct Phone Number? | Correct Phone Number? |
| CELLFON5 | float64 | Kỹ thuật khảo sát | Is this a cell phone? | Is this a cell phone? |
| CADULT1 | float64 | Kỹ thuật khảo sát | Are you 18 years of age or older? | Are you 18 years of age or older? |
| CELLSEX3 | float64 | Kỹ thuật khảo sát | Are you male or female? | Are you male or female? |
| PVTRESD3 | float64 | Kỹ thuật khảo sát | Do you live in a private residence? | Do you live in a private residence? |
| CCLGHOUS | float64 | Kỹ thuật khảo sát | Do you live in college housing? | Do you live in college housing? |
| CSTATE1 | float64 | Kỹ thuật khảo sát | Do you currently live in ____(state)____? | Do you currently live in ____(state)____? |
| LANDLINE | float64 | Kỹ thuật khảo sát | Do you also have a landline telephone? | Do you also have a landline telephone? |
| HHADULT | float64 | Kỹ thuật khảo sát | Number of Adults in Household | Number of Adults in Household |
| SEXVAR | float64 | Định tính (mã mức) | Sex of Respondent | Sex of Respondent |
| GENHLTH | float64 | Thứ bậc | General Health | General Health |
| PHYSHLTH | float64 | Định lượng | Number of Days Physical Health Not Good | Number of Days Physical Health Not Good |
| MENTHLTH | float64 | Định lượng | Number of Days Mental Health Not Good | Number of Days Mental Health Not Good |
| POORHLTH | float64 | Định lượng | Poor Physical or Mental Health | Poor Physical or Mental Health |
| PRIMINS2 | float64 | Định tính (mã mức) | What is Your Current Primary Source of Health Care Coverage? | What is Your Current Primary Source of Health Care Coverage? |
| PERSDOC3 | float64 | Định tính (mã mức) | Have Personal Health Care Provider? | Have Personal Health Care Provider? |
| MEDCOST1 | float64 | Nhị phân | Could Not Afford To See Doctor | Could Not Afford To See Doctor |
| CHECKUP1 | float64 | Thứ bậc | Length of time since last routine checkup | Length of time since last routine checkup |
| EXERANY2 | float64 | Nhị phân | Exercise in Past 30 Days | Exercise in Past 30 Days |
| LASTDEN4 | float64 | Thứ bậc | Last Visited Dentist or Dental Clinic | Last Visited Dentist or Dental Clinic |
| RMVTETH4 | float64 | Thứ bậc | Number of Permanent Teeth Removed | Number of Permanent Teeth Removed |
| CVDINFR4 | float64 | Nhị phân | Ever Diagnosed with Heart Attack | Ever Diagnosed with Heart Attack |
| CVDCRHD4 | float64 | Nhị phân | Ever Diagnosed with Angina or Coronary Heart Disease | Ever Diagnosed with Angina or Coronary Heart Disease |
| CVDSTRK3 | float64 | Nhị phân | Ever Diagnosed with a Stroke | Ever Diagnosed with a Stroke |
| ASTHMA3 | float64 | Nhị phân | Ever Told Had Asthma | Ever Told Had Asthma |
| ASTHNOW | float64 | Nhị phân | Still Have Asthma | Still Have Asthma |
| CHCSCNC1 | float64 | Nhị phân | (Ever told) (you had) skin cancer that is not melanoma? | (Ever told) (you had) skin cancer that is not melanoma? |
| CHCOCNC1 | float64 | Nhị phân | (Ever told) (you had) melanoma or any other types of cancer? | (Ever told) (you had) melanoma or any other types of cancer? |
| CHCCOPD3 | float64 | Nhị phân | Ever told you had C.O.P.D. emphysema or chronic bronchitis? | Ever told you had C.O.P.D. emphysema or chronic bronchitis? |
| ADDEPEV3 | float64 | Nhị phân | (Ever told) you had a depressive disorder | (Ever told) you had a depressive disorder |
| CHCKDNY2 | float64 | Nhị phân | Ever told you have kidney disease? | Ever told you have kidney disease? |
| HAVARTH4 | float64 | Nhị phân | Told Had Arthritis | Told Had Arthritis |
| DIABETE4 | float64 | Định tính (mã mức) | (Ever told) you had diabetes | (Ever told) you had diabetes |
| DIABAGE4 | float64 | Định lượng | Age When First Told You Had Diabetes | Age When First Told You Had Diabetes |
| MARITAL | float64 | Định tính (mã mức) | Marital Status | Marital Status |
| EDUCA | float64 | Thứ bậc | Education Level | Education Level |
| RENTHOM1 | float64 | Định tính (mã mức) | Own or Rent Home | Own or Rent Home |
| NUMHHOL4 | float64 | Nhị phân | Household Landline Telephones | Household Landline Telephones |
| NUMPHON4 | float64 | Định lượng | Residential Landline Phones | Residential Landline Phones |
| CPDEMO1C | float64 | Định lượng | Do you have a cell phone for your personal use? | Do you have a cell phone for your personal use? |
| VETERAN3 | float64 | Nhị phân | Are You A Veteran | Are You A Veteran |
| EMPLOY1 | float64 | Định tính (mã mức) | Employment Status | Employment Status |
| CHILDREN | float64 | Định lượng | Number of Children in Household | Number of Children in Household |
| INCOME3 | float64 | Thứ bậc | Income Level | Income Level |
| PREGNANT | float64 | Nhị phân | Pregnancy Status | Pregnancy Status |
| WEIGHT2 | float64 | Cần xác minh thang đo | Reported Weight in Pounds | Reported Weight in Pounds |
| HEIGHT3 | float64 | Cần xác minh thang đo | Reported Height in Feet and Inches | Reported Height in Feet and Inches |
| DEAF | float64 | Nhị phân | Are you deaf or do you have serious difficulty hearing? | Are you deaf or do you have serious difficulty hearing? |
| BLIND | float64 | Nhị phân | Blind or Difficulty seeing | Blind or Difficulty seeing |
| DECIDE | float64 | Nhị phân | Difficulty Concentrating or Remembering | Difficulty Concentrating or Remembering |
| DIFFWALK | float64 | Nhị phân | Difficulty Walking or Climbing Stairs | Difficulty Walking or Climbing Stairs |
| DIFFDRES | float64 | Nhị phân | Difficulty Dressing or Bathing | Difficulty Dressing or Bathing |
| DIFFALON | float64 | Nhị phân | Difficulty Doing Errands Alone | Difficulty Doing Errands Alone |
| HADMAM | float64 | Nhị phân | Have You Ever Had a Mammogram | Have You Ever Had a Mammogram |
| HOWLONG | float64 | Thứ bậc | How Long since Last Mammogram | How Long since Last Mammogram |
| CERVSCRN | float64 | Nhị phân | Have you ever had a cervical cancer screening test? | Have you ever had a cervical cancer screening test? |
| CRVCLCNC | float64 | Định tính (mã mức) | Time since last cervical cancer screening test | Time since last cervical cancer screening test |
| CRVCLPAP | float64 | Nhị phân | Have a PAP test and recent cervical cancer screening | Have a PAP test and recent cervical cancer screening |
| CRVCLHPV | float64 | Nhị phân | Have an H.P.V. test and recent cervical cancer screening | Have an H.P.V. test and recent cervical cancer screening |
| HADHYST2 | float64 | Nhị phân | Had Hysterectomy | Had Hysterectomy |
| HADSIGM4 | float64 | Nhị phân | Ever Had Sigmoidoscopy/Colonoscopy | Ever Had Sigmoidoscopy/Colonoscopy |
| COLNSIGM | float64 | Định tính (mã mức) | Ever had a colonoscopy, sigmoidoscopy, or both | Ever had a colonoscopy, sigmoidoscopy, or both |
| COLNTES1 | float64 | Định tính (mã mức) | How long since you had colonoscopy | How long since you had colonoscopy |
| SIGMTES1 | float64 | Định tính (mã mức) | How long since you had sigmoidoscopy | How long since you had sigmoidoscopy |
| LASTSIG4 | float64 | Định tính (mã mức) | Time Since Last Sigmoidoscopy/Colonoscopy | Time Since Last Sigmoidoscopy/Colonoscopy |
| COLNCNCR | float64 | Nhị phân | Ever had any other kind of test for colorectal cancer | Ever had any other kind of test for colorectal cancer |
| VIRCOLO1 | float64 | Nhị phân | Ever had a virtual colonoscopy | Ever had a virtual colonoscopy |
| VCLNTES2 | float64 | Định tính (mã mức) | How long since you had virtual colonoscopy | How long since you had virtual colonoscopy |
| SMALSTOL | float64 | Nhị phân | Ever had stool test? | Ever had stool test? |
| STOLTEST | float64 | Định tính (mã mức) | How long since you had stool test? | How long since you had stool test? |
| STOOLDN2 | float64 | Nhị phân | Ever had stool DNA test? | Ever had stool DNA test? |
| BLDSTFIT | float64 | Nhị phân | Was test part of Cologuard test? | Was test part of Cologuard test? |
| SDNATES1 | float64 | Định tính (mã mức) | How long since you had stool DNA | How long since you had stool DNA |
| SMOKE100 | float64 | Nhị phân | Smoked at Least 100 Cigarettes | Smoked at Least 100 Cigarettes |
| SMOKDAY2 | float64 | Thứ bậc | Frequency of Days Now Smoking | Frequency of Days Now Smoking |
| USENOW3 | float64 | Thứ bậc | Use of Smokeless Tobacco Products | Use of Smokeless Tobacco Products |
| ECIGNOW3 | float64 | Thứ bậc | Do you now use e-cigarettes, or vaping products every day, some days, or not at all? | Do you now use e-cigarettes, or vaping products every day, some days, or not at all? |
| LCSFIRST | float64 | Định lượng | How old when you first started smoking? | How old when you first started smoking? |
| LCSNUMCG | float64 | Định lượng | On average, how many cigarettes do you smoke each day? | On average, how many cigarettes do you smoke each day? |
| LCSCTSC1 | float64 | Nhị phân | Did you have a CT or CAT scan? | Did you have a CT or CAT scan? |
| LCSSCNCR | float64 | Nhị phân | Were any CT or CAT scans done to check for lung cancer? | Were any CT or CAT scans done to check for lung cancer? |
| LCSCTWHN | float64 | Định tính (mã mức) | When did you have your most recent CT or CAT scan? | When did you have your most recent CT or CAT scan? |
| ALCDAY4 | float64 | Cần xác minh thang đo | Days in past 30 had alcoholic beverage | Days in past 30 had alcoholic beverage |
| AVEDRNK4 | float64 | Định lượng | Avg alcoholic drinks per day in past 30 | Avg alcoholic drinks per day in past 30 |
| DRNK3GE5 | float64 | Định lượng | Binge Drinking | Binge Drinking |
| MAXDRNKS | float64 | Định lượng | Most drinks on single occasion past 30 days | Most drinks on single occasion past 30 days |
| FLUSHOT7 | float64 | Nhị phân | Adult flu shot/spray past 12 mos | Adult flu shot/spray past 12 mos |
| FLSHTMY3 | float64 | Cần xác minh thang đo | When did you receive your most recent seasonal flu shot/spray? | When did you receive your most recent seasonal flu shot/spray? |
| IMFVPLA5 | float64 | Định tính (mã mức) | Where did you get your last flu shot/vaccine? | Where did you get your last flu shot/vaccine? |
| PNEUVAC4 | float64 | Nhị phân | Pneumonia shot ever | Pneumonia shot ever |
| HIVTST7 | float64 | Nhị phân | Ever tested H.I.V. | Ever tested H.I.V. |
| HIVTSTD3 | float64 | Cần xác minh thang đo | Month and Year of Last HIV Test | Month and Year of Last HIV Test |
| HIVRISK5 | float64 | Nhị phân | Do Any High Risk Situations Apply | Do Any High Risk Situations Apply |
| PDIABTS1 | float64 | Định tính (mã mức) | When was your last blood test for high blood sugar? | When was your last blood test for high blood sugar? |
| PREDIAB2 | float64 | Định tính (mã mức) | Ever been told by a doctor or other health professional that you have pre-diabetes or borderline diabetes? | Ever been told by a doctor or other health professional that you have pre-diabetes or borderline diabetes? |
| DIABTYPE | float64 | Định tính (mã mức) | What type of diabetes do you have? | What type of diabetes do you have? |
| INSULIN1 | float64 | Nhị phân | Now Taking Insulin | Now Taking Insulin |
| CHKHEMO3 | float64 | Định lượng | Times Checked for Glycosylated Hemoglobin | Times Checked for Glycosylated Hemoglobin |
| EYEEXAM1 | float64 | Định tính (mã mức) | Last Eye Exam Where Pupils Were Dilated | Last Eye Exam Where Pupils Were Dilated |
| DIABEYE1 | float64 | Định tính (mã mức) | When was the last time a they took a photo of the back of your eye? | When was the last time a they took a photo of the back of your eye? |
| DIABEDU1 | float64 | Định tính (mã mức) | When was the last time you took a course or class in how to manage your diabetes? | When was the last time you took a course or class in how to manage your diabetes? |
| FEETSORE | float64 | Nhị phân | Ever Had Feet Sores or Irritations Lasting More Than Four Weeks | Ever Had Feet Sores or Irritations Lasting More Than Four Weeks |
| ARTHEXER | float64 | Nhị phân | Dr. Suggest Use of Physical Activity or Exercise for Arthritis or Joint Symptoms | Dr. Suggest Use of Physical Activity or Exercise for Arthritis or Joint Symptoms |
| SHINGLE2 | float64 | Nhị phân | Have you ever had the shingles or zoster vaccine? | Have you ever had the shingles or zoster vaccine? |
| HPVADVC4 | float64 | Nhị phân | Have you ever had an H.P.V. vaccination? | Have you ever had an H.P.V. vaccination? |
| HPVADSH1 | float64 | Cần xác minh thang đo | How many HPV shots did you receive? | How many HPV shots did you receive? |
| TETANUS1 | float64 | Định tính (mã mức) | Received Tetanus Shot Since 2005? | Received Tetanus Shot Since 2005? |
| CNCRDIFF | float64 | Định tính (mã mức) | How Many Types of Cancer? | How Many Types of Cancer? |
| CNCRAGE | float64 | Định lượng | Age Told Had Cancer | Age Told Had Cancer |
| CNCRTYP2 | float64 | Định tính (mã mức) | Type of Cancer | Type of Cancer |
| CSRVTRT3 | float64 | Định tính (mã mức) | Currently Receiving Treatment for Cancer | Currently Receiving Treatment for Cancer |
| CSRVDOC1 | float64 | Định tính (mã mức) | What Type of Doctor Provides Majority of Your Care | What Type of Doctor Provides Majority of Your Care |
| CSRVSUM | float64 | Nhị phân | Did You Receive a Summary of Cancer Treatments Received | Did You Receive a Summary of Cancer Treatments Received |
| CSRVRTRN | float64 | Nhị phân | Ever Receive Instructions From A Doctor For Follow-Up Check-Ups | Ever Receive Instructions From A Doctor For Follow-Up Check-Ups |
| CSRVINST | float64 | Nhị phân | Instructions Written or Printed | Instructions Written or Printed |
| CSRVINSR | float64 | Nhị phân | Did Health Insurance Pay For All Of Your Cancer Treatment | Did Health Insurance Pay For All Of Your Cancer Treatment |
| CSRVDEIN | float64 | Nhị phân | Ever Denied Insurance Coverage Because Of Your Cancer? | Ever Denied Insurance Coverage Because Of Your Cancer? |
| CSRVCLIN | float64 | Nhị phân | Participate In Clinical Trial As Part Of Cancer Treatment? | Participate In Clinical Trial As Part Of Cancer Treatment? |
| CSRVPAIN | float64 | Nhị phân | Currently Have Physical Pain From Cancer Or Treatment? | Currently Have Physical Pain From Cancer Or Treatment? |
| CSRVCTL2 | float64 | Định tính (mã mức) | Is Pain Under Control? | Is Pain Under Control? |
| PSATEST1 | float64 | Nhị phân | Ever Had PSA Test | Ever Had PSA Test |
| PSATIME1 | float64 | Định tính (mã mức) | Time Since Most Recent PSA Test | Time Since Most Recent PSA Test |
| PCPSARS2 | float64 | Định tính (mã mức) | What was the MAIN reason you had this PSA test? | What was the MAIN reason you had this PSA test? |
| PSASUGS1 | float64 | Định tính (mã mức) | Who first suggested this P.S.A. test? | Who first suggested this P.S.A. test? |
| PCSTALK2 | float64 | Định tính (mã mức) | Did you talk about the advantages or disadvantages of P.S.A. test | Did you talk about the advantages or disadvantages of P.S.A. test |
| CIMEMLO1 | float64 | Nhị phân | Have you experienced difficulties with thinking or memory that is happening more often or is getting worse? | Have you experienced difficulties with thinking or memory that is happening more often or is getting worse? |
| CDWORRY | float64 | Nhị phân | Are you worried about these difficulties with thinking or memory? | Are you worried about these difficulties with thinking or memory? |
| CDDISCU1 | float64 | Nhị phân | Have you discussed your difficulties with thinking with a health care provider? | Have you discussed your difficulties with thinking with a health care provider? |
| CDHOUS1 | float64 | Nhị phân | Given up day-to-day chores due to difficulties with thinking or memory | Given up day-to-day chores due to difficulties with thinking or memory |
| CDSOCIA1 | float64 | Nhị phân | Does difficulties with thinking or memory interfere with work or social activities | Does difficulties with thinking or memory interfere with work or social activities |
| CAREGIV1 | float64 | Định tính (mã mức) | Provided regular care for family or friend | Provided regular care for family or friend |
| CRGVREL5 | float64 | Định tính (mã mức) | Relationship Of Person To Whom You Are Giving Care? | Relationship Of Person To Whom You Are Giving Care? |
| CRGVPRB4 | float64 | Định tính (mã mức) | What Is The Main Health Problem, Illness, Disability For Care For Person? | What Is The Main Health Problem, Illness, Disability For Care For Person? |
| CRGVALZD | float64 | Nhị phân | Does Person Being Cared For Have Alzheimer — s Disease? | Does Person Being Cared For Have Alzheimerï¿½s Disease? |
| CRGVNURS | float64 | Nhị phân | Help with Nursing or Medical Tasks | Help with Nursing or Medical Tasks |
| CRGVPER2 | float64 | Nhị phân | Managed personal care | Managed personal care |
| CRGVHOU2 | float64 | Nhị phân | Managed household tasks | Managed household tasks |
| CRGVHRS2 | float64 | Định tính (mã mức) | How Many Hours Do You Provide Care For Person? | How Many Hours Do You Provide Care For Person? |
| CRGVLNG2 | float64 | Định tính (mã mức) | How Long Provided Care For Person. | How Long Provided Care For Person. |
| ACEDEPRS | float64 | Nhị phân | Live With Anyone Depressed, Mentally Ill, Or Suicidal? | Live With Anyone Depressed, Mentally Ill, Or Suicidal? |
| ACEDRINK | float64 | Nhị phân | Live With a Problem Drinker/Alcoholic? | Live With a Problem Drinker/Alcoholic? |
| ACEDRUGS | float64 | Nhị phân | Live With Anyone Who Used Illegal Drugs or Abused Prescriptions? | Live With Anyone Who Used Illegal Drugs or Abused Prescriptions? |
| ACEPRISN | float64 | Nhị phân | Live With Anyone Who Served TIme in Prison or Jail? | Live With Anyone Who Served TIme in Prison or Jail? |
| ACEDIVRC | float64 | Định tính (mã mức) | Were Your Parents Divorced/Seperated? | Were Your Parents Divorced/Seperated? |
| ACEPUNCH | float64 | Định tính (mã mức) | How Often Did Your Parents Beat Each Other Up? | How Often Did Your Parents Beat Each Other Up? |
| ACEHURT1 | float64 | Định tính (mã mức) | How Often Did A Parent Physically Hurt You In Any Way? | How Often Did A Parent Physically Hurt You In Any Way? |
| ACESWEAR | float64 | Định tính (mã mức) | How Often Did A Parent Swear At You? | How Often Did A Parent Swear At You? |
| ACETOUCH | float64 | Định tính (mã mức) | How Often Did Anyone Ever Touch You Sexually? | How Often Did Anyone Ever Touch You Sexually? |
| ACETTHEM | float64 | Định tính (mã mức) | How Often Did Anyone Make You Touch Them Sexually? | How Often Did Anyone Make You Touch Them Sexually? |
| ACEHVSEX | float64 | Định tính (mã mức) | How Often Did Anyone Ever Force You to Have Sex? | How Often Did Anyone Ever Force You to Have Sex? |
| ACEADSAF | float64 | Định tính (mã mức) | Did an adult make you feel safe and protected | Did an adult make you feel safe and protected |
| ACEADNED | float64 | Định tính (mã mức) | Did an adult make sure basic needs were met | Did an adult make sure basic needs were met |
| LSATISFY | float64 | Thứ bậc | Satisfaction with life | Satisfaction with life |
| EMTSUPRT | float64 | Thứ bậc | How often get emotional support needed | How often get emotional support needed |
| SDLONELY | float64 | Thứ bậc | How often do you feel lonely? | How often do you feel lonely? |
| SDHEMPLY | float64 | Nhị phân | Have you lost employment or had hours reduced? | Have you lost employment or had hours reduced? |
| FOODSTMP | float64 | Nhị phân | During the past 12 months have you received food stamps | During the past 12 months have you received food stamps |
| SDHFOOD1 | float64 | Thứ bậc | How often did the food that you bought not last, and you didn — t have money to get more? | How often did the food that you bought not last, and you didnï¿½t have money to get more? |
| SDHBILLS | float64 | Nhị phân | Were you not able to pay your bills? | Were you not able to pay your bills? |
| SDHUTILS | float64 | Nhị phân | Were you not able to pay utility bills or threatened to lose service? | Were you not able to pay utility bills or threatened to lose service? |
| SDHTRNSP | float64 | Nhị phân | Has a lack of reliable transportation kept you from appointments, meetings, work, or getting things needed | Has a lack of reliable transportation kept you from appointments, meetings, work, or getting things needed |
| HOWSAFE1 | float64 | Thứ bậc | Neighborhood Safe From Crime | Neighborhood Safe From Crime |
| MARIJAN1 | float64 | Định lượng | During the past 30 days, on how many days did you use marijuana or hashish? | During the past 30 days, on how many days did you use marijuana or hashish? |
| MARJSMOK | float64 | Nhị phân | Did you smoke marijuana or cannabis? | Did you smoke marijuana or cannabis? |
| MARJEAT | float64 | Nhị phân | Did you eat marijuana or cannabis? | Did you eat marijuana or cannabis? |
| MARJVAPE | float64 | Nhị phân | Did you vape marijuana or cannabis? | Did you vape marijuana or cannabis? |
| MARJDAB | float64 | Nhị phân | Did you dab marijuana or cannabis? | Did you dab marijuana or cannabis? |
| MARJOTHR | float64 | Nhị phân | Did you use marijuana or cannabis some other way? | Did you use marijuana or cannabis some other way? |
| USEMRJN4 | float64 | Cần xác minh thang đo | Chưa xác minh | Chưa xác minh |
| LASTSMK2 | float64 | Định tính (mã mức) | Interval Since Last Smoked | Interval Since Last Smoked |
| STOPSMK2 | float64 | Nhị phân | Stopped Smoking in past 12 months | Stopped Smoking in past 12 months |
| MENTCIGS | float64 | Nhị phân | Do you usually smoke menthol cigarettes? | Do you usually smoke menthol cigarettes? |
| MENTECIG | float64 | Nhị phân | Do you usually use menthol e-cigarettes? | Do you usually use menthol e-cigarettes? |
| HEATTBCO | float64 | Nhị phân | Have you heard of heated tobacco products? | Have you heard of heated tobacco products? |
| SSBSUGR2 | float64 | Cần xác minh thang đo | How often did you drink regular soda or pop that contains sugar? | How often did you drink regular soda or pop that contains sugar? |
| SSBFRUT3 | float64 | Cần xác minh thang đo | How often did you drink sugar-sweetened drinks? | How often did you drink sugar-sweetened drinks? |
| FIREARM5 | float64 | Nhị phân | Any Firearms in Home | Any Firearms in Home |
| GUNLOAD | float64 | Nhị phân | Any Firearms Loaded | Any Firearms Loaded |
| LOADULK2 | float64 | Nhị phân | Any Loaded Firearms Also Unlocked | Any Loaded Firearms Also Unlocked |
| RCSGEND1 | float64 | Cần xác minh thang đo | Chưa xác minh | Chưa xác minh |
| RCSXBRTH | float64 | Cần xác minh thang đo | Chưa xác minh | Chưa xác minh |
| RCSRLTN2 | float64 | Định tính (mã mức) | Relationship to child | Relationship to child |
| CASTHDX2 | float64 | Nhị phân | Hlth pro ever said child has asthma | Hlth pro ever said child has asthma |
| CASTHNO2 | float64 | Nhị phân | Child still have asthma? | Child still have asthma? |
| SOMALE | float64 | Định tính (mã mức) | Sexual orientation | Sexual orientation |
| SOFEMALE | float64 | Định tính (mã mức) | Sexual orientation | Sexual orientation |
| HADSEX | float64 | Nhị phân | Have you have sexual intercourse? | Have you have sexual intercourse? |
| PFPPRVN4 | float64 | Nhị phân | Did you do anything to keep from getting pregnant? | Did you do anything to keep from getting pregnant? |
| TYPCNTR9 | float64 | Định tính (mã mức) | What did you do to keep you from getting pregnant? | What did you do to keep you from getting pregnant? |
| NOBCUSE8 | float64 | Định tính (mã mức) | What was main reason for not doing anything to keep you from getting pregnant? | What was main reason for not doing anything to keep you from getting pregnant? |
| QSTVER | float64 | Kỹ thuật khảo sát | Questionnaire Version Identifier | Questionnaire Version Identifier |
| QSTLANG | float64 | Kỹ thuật khảo sát | Language identifier | Language identifier |
| HPVDSHT | float64 | Cần xác minh thang đo | Chưa xác minh | Chưa xác minh |
| ICFQSTVR | float64 | Kỹ thuật khảo sát | Chưa xác minh | Chưa xác minh |
| _METSTAT | float64 | Kỹ thuật khảo sát | Metropolitan Status | Metropolitan Status |
| _URBSTAT | float64 | Kỹ thuật khảo sát | Urban/Rural Status | Urban/Rural Status |
| MSCODE | float64 | Định danh | Metropolitan Status Code | Metropolitan Status Code |
| _STSTR | float64 | Kỹ thuật khảo sát | Sample Design Stratification Variable | Sample Design Stratification Variable |
| _STRWT | float64 | Kỹ thuật khảo sát | Stratum weight | Stratum weight |
| _RAWRAKE | float64 | Kỹ thuật khảo sát | Raw weighting factor used in raking | Raw weighting factor used in raking |
| _WT2RAKE | float64 | Kỹ thuật khảo sát | Design weight use in raking | Design weight use in raking |
| _IMPRACE | float64 | Kỹ thuật khảo sát | Imputed race/ethnicity value | Imputed race/ethnicity value |
| _CHISPNC | float64 | Định tính (mã mức) | Child Hispanic, Latino/a, or Spanish origin calculated variable | Child Hispanic, Latino/a, or Spanish origin calculated variable |
| _CRACE1 | float64 | Định tính (mã mức) | Child Non-Hispanic Race including Multiracial | Child Non-Hispanic Race including Multiracial |
| CAGEG | float64 | Kỹ thuật khảo sát | Four level child age | Four level child age |
| _CLLCPWT | float64 | Kỹ thuật khảo sát | Final child weight: Land-line and Cell-Phone data | Final child weight: Land-line and Cell-Phone data |
| _DUALUSE | float64 | Kỹ thuật khảo sát | Dual Phone Use Categories | Dual Phone Use Categories |
| _DUALCOR | float64 | Kỹ thuật khảo sát | Dual Phone Use Correction Factor | Dual Phone Use Correction Factor |
| _LLCPWT2 | float64 | Kỹ thuật khảo sát | Truncated design weight used in adult combined land line and cell phone raking | Truncated design weight used in adult combined land line and cell phone raking |
| _LLCPWT | float64 | Kỹ thuật khảo sát | Final weight: Land-line and cell-phone data | Final weight: Land-line and cell-phone data |
| _RFHLTH | float64 | Định tính (mã mức) | Adults with good or better health | Adults with good or better health |
| _PHYS14D | float64 | Thứ bậc | Computed Physical Health Status | Computed Physical Health Status |
| _MENT14D | float64 | Thứ bậc | Computed Mental Health Status | Computed Mental Health Status |
| _HLTHPL2 | float64 | Định tính (mã mức) | Have any health insurance | Have any health insurance |
| _HCVU654 | float64 | Định tính (mã mức) | Respondents aged 18-64 with health insurance | Respondents aged 18-64 with health insurance |
| _TOTINDA | float64 | Định tính (mã mức) | Leisure Time Physical Activity Calculated Variable | Leisure Time Physical Activity Calculated Variable |
| _EXTETH3 | float64 | Định tính (mã mức) | Adults aged 18+ that have had permanent teeth extracted | Adults aged 18+ that have had permanent teeth extracted |
| _ALTETH3 | float64 | Định tính (mã mức) | Adults aged 65+ who have had all their natural teeth extracted | Adults aged 65+ who have had all their natural teeth extracted |
| _DENVST3 | float64 | Định tính (mã mức) | Adults that have visited a dentist, dental hygenist or dental clinic within the past year | Adults that have visited a dentist, dental hygenist or dental clinic within the past year |
| _MICHD | float64 | Định tính (mã mức) | Ever had CHD or MI | Ever had CHD or MI |
| _LTASTH1 | float64 | Định tính (mã mức) | Lifetime Asthma Calculated Variable | Lifetime Asthma Calculated Variable |
| _CASTHM1 | float64 | Định tính (mã mức) | Current Asthma Calculated Variable | Current Asthma Calculated Variable |
| _ASTHMS1 | float64 | Định tính (mã mức) | Computed Asthma Status | Computed Asthma Status |
| _DRDXAR2 | float64 | Định tính (mã mức) | Respondents diagnosed with arthritis | Respondents diagnosed with arthritis |
| _MRACE1 | float64 | Định tính (mã mức) | Calculated non-Hispanic Race including multiracial | Calculated non-Hispanic Race including multiracial |
| _HISPANC | float64 | Định tính (mã mức) | Hispanic, Latino/a, or Spanish origin calculated variable | Hispanic, Latino/a, or Spanish origin calculated variable |
| _RACE | float64 | Định tính (mã mức) | Computed Race-Ethnicity grouping | Computed Race-Ethnicity grouping |
| _RACEG21 | float64 | Định tính (mã mức) | Create Computed Non-Hispanic Whites/All Others Race Categories Race/Ethnic Group Codes Used In Post-Stratification Variable | Create Computed Non-Hispanic Whites/All Others Race Categories Race/Ethnic Group Codes Used In Post-Stratification Variable |
| _RACEGR3 | float64 | Định tính (mã mức) | Computed Five level race/ethnicity category. | Computed Five level race/ethnicity category. |
| _RACEPRV | float64 | Định tính (mã mức) | Computed race groups used for internet prevalence tables | Computed race groups used for internet prevalence tables |
| _SEX | float64 | Định tính (mã mức) | Calculated sex variable | Calculated sex variable |
| _AGEG5YR | float64 | Thứ bậc | Reported age in five-year age categories calculated variable | Reported age in five-year age categories calculated variable |
| _AGE65YR | float64 | Định tính (mã mức) | Reported age in two age groups calculated variable | Reported age in two age groups calculated variable |
| _AGE80 | float64 | Định lượng | Imputed Age value collapsed above 80 | Imputed Age value collapsed above 80 |
| _AGE_G | float64 | Thứ bậc | Imputed age in six groups | Imputed age in six groups |
| HTIN4 | float64 | Định lượng | Computed Height in Inches | Computed Height in Inches |
| HTM4 | float64 | Định lượng | Computed Height in Meters | Computed Height in Meters |
| WTKG3 | float64 | Định lượng | Computed Weight in Kilograms | Computed Weight in Kilograms |
| _BMI5 | float64 | Định lượng | Computed body mass index | Computed body mass index |
| _BMI5CAT | float64 | Thứ bậc | Computed body mass index categories | Computed body mass index categories |
| _RFBMI5 | float64 | Định tính (mã mức) | Overweight or obese calculated variable | Overweight or obese calculated variable |
| _CHLDCNT | float64 | Định tính (mã mức) | Computed number of children in household | Computed number of children in household |
| _EDUCAG | float64 | Thứ bậc | Computed level of education completed categories | Computed level of education completed categories |
| _INCOMG1 | float64 | Thứ bậc | Computed income categories | Computed income categories |
| _RFMAM23 | float64 | Định tính (mã mức) | Women respondents aged 40+ who have had a mammogram in the past two years | Women respondents aged 40+ who have had a mammogram in the past two years |
| _MAM402Y | float64 | Định tính (mã mức) | Women respondents aged 40-74 that have had a mammogram in the past two years | Women respondents aged 40-74 that have had a mammogram in the past two years |
| _CRVSCRN | float64 | Định tính (mã mức) | Female respondents that have had a cervical screening test | Female respondents that have had a cervical screening test |
| _RFPAP37 | float64 | Định tính (mã mức) | Female respondents with and intact cervix, aged 21-65, who have had a pap test in the past three years | Female respondents with and intact cervix, aged 21-65, who have had a pap test in the past three years |
| _HPV5YR1 | float64 | Định tính (mã mức) | Female respondents with and intact cervix, aged 30-65, who have had an HPV test in the past five years | Female respondents with and intact cervix, aged 30-65, who have had an HPV test in the past five years |
| _PAPHPV1 | float64 | Định tính (mã mức) | Female respondents with an intact cervix, aged 21-65 that have had a pap test in last 3 years or aged 30-65 that have had an HPV test in last 5 years | Female respondents with an intact cervix, aged 21-65 that have had a pap test in last 3 years or aged 30-65 that have had an HPV test in last 5 years |
| _HADCOLN | float64 | Định tính (mã mức) | Had colonoscopy calculated variable | Had colonoscopy calculated variable |
| _CLNSCP2 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a colonoscopy within the past ten years | Respondents aged 45-75 who have had a colonoscopy within the past ten years |
| _HADSIGM | float64 | Định tính (mã mức) | Had sigmoidoscopy calculated variable | Had sigmoidoscopy calculated variable |
| _SGMSCP2 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a sigmoidoscopy within the past five years | Respondents aged 45-75 who have had a sigmoidoscopy within the past five years |
| _SGMS102 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a sigmoidoscopy within the past ten years | Respondents aged 45-75 who have had a sigmoidoscopy within the past ten years |
| _RFBLDS6 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a stool test within the past year | Respondents aged 45-75 who have had a stool test within the past year |
| _STOLDN2 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a stool DNA test within the past three years | Respondents aged 45-75 who have had a stool DNA test within the past three years |
| _VIRCOL2 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a virtual colonoscopy within the past five years | Respondents aged 45-75 who have had a virtual colonoscopy within the past five years |
| _SBONTI2 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have had a sigmoidoscopy within the past ten years and a blood stool test in the past year | Respondents aged 45-75 who have had a sigmoidoscopy within the past ten years and a blood stool test in the past year |
| _CRCREC3 | float64 | Định tính (mã mức) | Respondents aged 45-75 who have fully met the USPSTF recommendations | Respondents aged 45-75 who have fully met the USPSTF recommendations |
| _SMOKER3 | float64 | Thứ bậc | Computed Smoking Status | Computed Smoking Status |
| _RFSMOK3 | float64 | Định tính (mã mức) | Current Smoking Calculated Variable | Current Smoking Calculated Variable |
| _CURECI3 | float64 | Định tính (mã mức) | Current E-cigarette User Calculated Variable | Current E-cigarette User Calculated Variable |
| LCSLAST_ | float64 | Định lượng | How old when you last smoked? | How old when you last smoked? |
| LCSNUMC_ | float64 | Định lượng | On average, how many cigarettes do you smoke each day? | On average, how many cigarettes do you smoke each day? |
| _LCSAGE | float64 | Định tính (mã mức) | Lung Cancer Screening Age Groups | Lung Cancer Screening Age Groups |
| _LCSYSMK | float64 | Định lượng | Number of years smoked cigarettes | Number of years smoked cigarettes |
| _PACKDAY | float64 | Cần xác minh thang đo | Number of packs of cigarettes smoked per day | Number of packs of cigarettes smoked per day |
| _PACKYRS | float64 | Cần xác minh thang đo | Years smoked reported packs per day | Years smoked reported packs per day |
| _LCSYQTS | float64 | Định lượng | Number of years since quit smoking cigarettes | Number of years since quit smoking cigarettes |
| _LCSSMKG | float64 | Định tính (mã mức) | LCS Smoking Group | LCS Smoking Group |
| _LCSELIG | float64 | Định tính (mã mức) | USPSTF eligibility for Screening | USPSTF eligibility for Screening |
| _LCSCTSN | float64 | Định tính (mã mức) | Had Chest CT Scan for Lung Cancer | Had Chest CT Scan for Lung Cancer |
| _LCSPSTF | float64 | Định tính (mã mức) | Meet USPSTF Lung Cancer Screening Guidelines | Meet USPSTF Lung Cancer Screening Guidelines |
| DRNKANY6 | float64 | Định tính (mã mức) | Drink any alcoholic beverages in past 30 days | Drink any alcoholic beverages in past 30 days |
| DROCDY4_ | float64 | Cần xác minh thang đo | Computed drink-occasions-per-day | Computed drink-occasions-per-day |
| _RFBING6 | float64 | Định tính (mã mức) | Binge Drinking Calculated Variable | Binge Drinking Calculated Variable |
| _DRNKWK3 | float64 | Cần xác minh thang đo | Computed number of drinks of alcohol beverages per week | Computed number of drinks of alcohol beverages per week |
| _RFDRHV9 | float64 | Định tính (mã mức) | Heavy Alcohol Consumption Calculated Variable | Heavy Alcohol Consumption Calculated Variable |
| _FLSHOT7 | float64 | Định tính (mã mức) | Flu Shot Calculated Variable | Flu Shot Calculated Variable |
| _PNEUMO3 | float64 | Định tính (mã mức) | Pneumonia Vaccination Calculated Variable | Pneumonia Vaccination Calculated Variable |
| _AIDTST4 | float64 | Định tính (mã mức) | Ever been tested for HIV calculated variable | Ever been tested for HIV calculated variable |

## Thuộc tính tiềm năng

| variable | meaning_vi | kind | domain_documented | unit | special_codes | missing_pct | reason | leakage |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GENHLTH | Tự đánh giá sức khỏe tổng quát | Thứ bậc | 1; 2; 3; 4; 5; 7; 9; BLANK | mức | 7 = Don’t know/Not Sure; 9 = Refused; BLANK = Not asked or Missing | 0.001 | Chất lượng sức khỏe | Có thể phản ánh bệnh hiện có |
| PHYSHLTH | Số ngày sức khỏe thể chất kém | Định lượng | 1 - 30; 88; 77; 99; BLANK | ngày/30 ngày | 77 = Don’t know/Not sure; 99 = Refused; BLANK = Not asked or Missing | 0.001 | Chất lượng sức khỏe | Có thể phản ánh bệnh hiện có |
| MENTHLTH | Số ngày sức khỏe tinh thần kém | Định lượng | 1 - 30; 88; 77; 99; BLANK | ngày/30 ngày | 77 = Don’t know/Not sure; 99 = Refused; BLANK = Not asked or Missing | 0.001 | Chất lượng sức khỏe | Có thể phản ánh bệnh hiện có |
| PRIMINS2 | Nguồn bảo hiểm y tế chính | Định tính (mã mức) | 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 88; 77; 99; BLANK | mã | 77 = Don’t know/Not Sure; 99 = Refused; BLANK = Not asked or Missing | 0.001 | Tiếp cận y tế | Có thể liên quan khả năng được chẩn đoán |
| MEDCOST1 | Không khám được vì chi phí | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing | 0.001 | Tiếp cận y tế | Có thể liên quan khả năng được chẩn đoán |
| CHECKUP1 | Thời gian từ lần khám định kỳ gần nhất | Thứ bậc | 1; 2; 3; 4; 7; 8; 9; BLANK | mức | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing | 0.0 | Tiếp cận y tế | Có thể thay đổi sau chẩn đoán |
| EXERANY2 | Có vận động ngoài công việc trong tháng qua | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure; 9 = Refused; BLANK = Not asked or Missing | 0.001 | Thói quen vận động | Hành vi có thể thay đổi sau chẩn đoán |
| CVDINFR4 | Từng được báo bị nhồi máu cơ tim | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing | 0.0 | Tiền sử tim mạch | Không rõ trình tự thời gian |
| CHCKDNY2 | Từng được báo mắc bệnh thận | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know / Not sure; 9 = Refused; BLANK = Not asked or Missing | 0.001 | Tiền sử bệnh lý | Có thể liên quan biến chứng |
| DIABETE4 | Từng được báo mắc đái tháo đường | Định tính (mã mức) | 1; 2; 3; 4; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure — Go to Section 07.01 AGE; 9 = Refused — Go to Section 07.01 AGE; BLANK = Not asked or Missing | 0.001 | Nhãn dự kiến | Cao — chính là nhãn |
| DIABAGE4 | Tuổi khi được chẩn đoán | Định lượng | 1 - 97; 98; 99; BLANK | tuổi | 98 = Don’t know/Not sure; 99 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 85.621 | Kiểm tra câu hỏi rẽ nhánh | Cao — trực tiếp và rẽ nhánh |
| EDUCA | Trình độ học vấn cao nhất | Thứ bậc | 1; 2; 3; 4; 5; 6; 9; BLANK | mức | 9 = Refused; BLANK = Not asked or Missing | 0.002 | Nhân khẩu học | Đại diện gián tiếp điều kiện xã hội |
| INCOME3 | Nhóm thu nhập hộ gia đình | Thứ bậc | 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 11; 77; 99; BLANK | mức USD/năm | 77 = Don’t know/Not sure; 99 = Refused; BLANK = Not asked or Missing | 2.025 | Nhân khẩu học | Thiếu có chọn lọc |
| SMOKE100 | Từng hút ít nhất 100 điếu thuốc | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure — Go to Section 11.03 USENOW3; 9 = Refused — Go to Section 11.03 USENOW3; BLANK = Not asked or Missing | 6.306 | Tiền sử hút thuốc | Tự báo cáo |
| PDIABTS1 | Kiểm tra đường huyết trong ba năm qua | Định tính (mã mức) | 1; 2; 3; 4; 5; 6; 7; 8; 9; BLANK | mã | 7 = Don’t know / Not sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 1 | 65.223 | Kiểm tra mô-đun tiền đái tháo đường | Cao — rẽ nhánh theo tình trạng bệnh |
| PREDIAB2 | Tiền sử tiền đái tháo đường | Định tính (mã mức) | 1; 2; 3; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 1; If Section 06.12, DIABETE4, is coded 4 automatically code Module 01.02, PREDIAB2, equal to 1 (yes); | 65.216 | Kiểm tra câu hỏi liên quan nhãn | Cao — liên quan trực tiếp đến nhóm nhãn |
| DIABTYPE | Loại đái tháo đường | Định tính (mã mức) | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.981 | Kiểm tra câu hỏi sau chẩn đoán | Cao — trực tiếp và rẽ nhánh |
| INSULIN1 | Hiện dùng insulin | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not Sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.981 | Kiểm tra biến điều trị | Cao — điều trị và rẽ nhánh |
| CHKHEMO3 | Số lần kiểm tra HbA1c | Định lượng | 1 - 76; 88; 98; 77; 99; BLANK | lần | 98 = Never heard of — A one C — test; 77 = Don’t know/Not sure; 99 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.982 | Kiểm tra theo dõi bệnh | Cao — theo dõi và rẽ nhánh |
| EYEEXAM1 | Lần khám mắt có giãn đồng tử gần nhất | Định tính (mã mức) | 1; 2; 3; 4; 6; 7; 8; 9; BLANK | mức | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.984 | Kiểm tra theo dõi bệnh | Cao — rẽ nhánh trong mô-đun đái tháo đường |
| DIABEYE1 | Đái tháo đường ảnh hưởng đến mắt | Định tính (mã mức) | 1; 2; 3; 4; 7; 8; 9; BLANK | mã | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.985 | Kiểm tra biến chứng | Cao — biến chứng và rẽ nhánh |
| DIABEDU1 | Từng học cách tự quản lý đái tháo đường | Định tính (mã mức) | 1; 2; 3; 4; 5; 6; 7; 8; 9; BLANK | mã | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.985 | Kiểm tra chăm sóc bệnh | Cao — quản lý bệnh và rẽ nhánh |
| FEETSORE | Vết loét chân lâu lành | Nhị phân | 1; 2; 7; 9; BLANK | mã | 7 = Don’t know/Not sure; 9 = Refused; BLANK = Not asked or Missing Notes: Section 06.12, DIABETE4, is coded 2, 3, 4, 7, 9, or Missing | 96.986 | Kiểm tra theo dõi bệnh | Cao — rẽ nhánh trong mô-đun đái tháo đường |
| _SEX | Giới tính ghi nhận cho phân tích | Định tính (mã mức) | 1; 2 | mã |  | 0.0 | Nhân khẩu học | Đánh giá sai lệch giữa nhóm giới tính |
| _AGEG5YR | Nhóm tuổi | Thứ bậc | 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 11; 12; 13; 14 | nhóm | 14 = Don’t know/Refused/Missing Notes: 7 <= AGE <= 9 | 0.0 | Nhân khẩu học | Đánh giá sai lệch giữa nhóm tuổi |
| _BMI5 | BMI tính từ chiều cao và cân nặng | Định lượng | 1 - 9999; BLANK | kg/m², mã ×100 | BLANK = Don’t know/Refused/Missing Notes: WTKG3 = 777 or 999 or HTM4 = 777 or 999 | 9.404 | Chỉ số cơ thể | Có thể thay đổi sau chẩn đoán |
| _BMI5CAT | Nhóm BMI | Thứ bậc | 1; 2; 3; 4; BLANK | nhóm | BLANK = Don’t know/Refused/Missing Notes: _BMI5 = 9999 | 9.404 | Chỉ số cơ thể | Trùng thông tin với BMI |
| DRNKANY6 | Có uống đồ uống có cồn trong 30 ngày qua | Định tính (mã mức) | 1; 2; 7; 9 | mã | 7 = Don’t know/Not Sure Notes: ALCDAY4=777; 9 = Refused/Missing Notes: ALCDAY4=999, Missing | 0.0 | Thói quen uống rượu | Hành vi có thể thay đổi sau chẩn đoán |

## Giai đoạn 3 — Vai trò trong tập trung gian

| Mã gốc | Tên tiếng Việt | Nhóm | Ô trống ở Raw Data | Lý do giữ |
| --- | --- | --- | --- | --- |
| _BMI5 | BMI từ chiều cao và cân nặng | Chỉ số sức khỏe | 9,40% | Giữ thông tin liên tục thay cho nhóm BMI. |
| GENHLTH | Sức khỏe tổng quát tự đánh giá | Chỉ số sức khỏe | 0,00% | Bổ sung cảm nhận sức khỏe chung. |
| PHYSHLTH | Số ngày sức khỏe thể chất kém | Chỉ số sức khỏe | 0,00% | Giữ số ngày thay cho nhóm dẫn xuất. |
| MENTHLTH | Số ngày sức khỏe tinh thần kém | Chỉ số sức khỏe | 0,00% | Giữ số ngày thay cho nhóm dẫn xuất. |
| CHCKDNY2 | Từng được báo mắc bệnh thận | Tiền sử bệnh lý | 0,00% | Khảo sát bệnh đồng mắc. |
| CVDINFR4 | Từng được báo nhồi máu cơ tim | Tiền sử bệnh lý | 0,00% | Khảo sát tiền sử tim mạch. |
| EXERANY2 | Vận động ngoài công việc trong tháng qua | Lối sống và sinh hoạt | 0,00% | Đại diện vận động giải trí hoặc tập luyện. |
| SMOKE100 | Từng hút ít nhất 100 điếu thuốc | Lối sống và sinh hoạt | 6,31% | Chỉ dấu tiền sử hút thuốc đơn giản. |
| DRNKANY6 | Uống đồ có cồn trong 30 ngày qua | Lối sống và sinh hoạt | 0,00% | Chỉ cần trạng thái có uống, thay cho mã tần suất nhiều đơn vị. |
| _AGEG5YR | Nhóm tuổi 5 năm | Nhân khẩu học | 0,00% | Dễ thu thập, giữ chi tiết hơn nhóm tuổi gộp. |
| _SEX | Giới tính ghi nhận trong dữ liệu | Nhân khẩu học | 0,00% | Khảo sát khác biệt nhóm; lưu ý phạm vi hai mức của trường này. |
| EDUCA | Trình độ học vấn cao nhất | Nhân khẩu học | 0,00% | Đại diện một phần điều kiện xã hội. |
| INCOME3 | Nhóm thu nhập hộ gia đình | Nhân khẩu học | 2,03% | Bổ sung điều kiện kinh tế. |
| PRIMINS2 | Nguồn bảo hiểm y tế chính | Tiếp cận dịch vụ y tế | 0,00% | Giữ chi tiết về loại bảo hiểm và tình trạng không có bảo hiểm. |
| MEDCOST1 | Không khám được vì chi phí | Tiếp cận dịch vụ y tế | 0,00% | Đại diện rào cản tài chính khi cần khám. |
| CHECKUP1 | Thời gian từ lần khám định kỳ gần nhất | Tiếp cận dịch vụ y tế | 0,00% | Mô tả mức độ tiếp xúc dịch vụ y tế. |

**Diabetes_binary** là nhãn số nguyên 0/1, tạo từ DIABETE4 = 3 và 1 tương ứng. **DIABETE4** là nhãn gốc đối chiếu. **_STATE** và **SEQNO** tạo khóa ghép. **_LLCPWT** là trọng số, **_STSTR** là tầng mẫu và **_PSU** là đơn vị lấy mẫu sơ cấp. Năm trường này và hai cột nhãn nằm ngoài danh sách đầu vào mô hình.

[Bảng đặc trưng được chọn](../results/tables/02_data_selection/selected_features.csv) có miền, đơn vị, định nghĩa, mã đặc biệt, tỷ lệ thiếu, rủi ro và cách thu thập. [Bảng cột ngoài tập đặc trưng](../results/tables/02_data_selection/excluded_features.csv) ghi lý do cho từng cột và đánh dấu các cột còn thiếu định nghĩa Codebook.

## Giai đoạn 4 — Biểu diễn trong tập đã làm sạch

- **BMI** thay cho **_BMI5**. Chia mã nguyên gốc cho 100 theo hai chữ số thập phân ngầm định. Kiểu nullable Float64, đơn vị kg/m². Miền được mã hóa là 0,01–99,99 kg/m² với bước 0,01.
- **PHYSHLTH** và **MENTHLTH** dùng số ngày từ 0 đến 30. Mã 88 chuyển thành 0 ngày. Mã không biết và từ chối được lưu thành ô thiếu.
- **PRIMINS2 = 88** biểu thị không có bảo hiểm. **CHECKUP1 = 8** biểu thị chưa từng khám. Cả hai nhóm vẫn hợp lệ.
- **SEQNO** là chuỗi 10 chữ số sau khi bóc phần bao literal bytes. Dùng kiểu string cho trường này khi đọc CSV bằng Pandas.
- Các đặc trưng mã nguyên dùng kiểu nullable Int64 trong notebook. CSV biểu diễn giá trị thiếu bằng ô trống. Module làm sạch công bố danh sách CLEAN_FEATURES cho giai đoạn sau.

[Quy tắc, miền giá trị và chú giải Codebook của 16 đặc trưng](../results/tables/03_data_cleaning/cleaning_rules.csv)

## Giai đoạn 6 — Tên đầu vào và ánh xạ biến đổi

Các tệp train.csv, validation.csv và test.csv giữ 16 tên đặc trưng cơ sở và nhãn Diabetes_binary. Bản tiền xử lý có 53 chiều. Các trường khảo sát và DIABETE4 nằm ở CSV metadata. Ghép đối chiếu theo row_index bắt đầu từ 0 trên từng tập. Kiểm tra hash của cả hai tệp trước khi ghép. [Tên và nghĩa từng chiều sau mã hóa](../results/tables/05_preprocessing/feature_names.csv)
