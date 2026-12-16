"""
ITU course registration helper.

Sends the selected CRNs to ITU's registration API with the student's session
token, so it can be run on a schedule the moment registration opens.
Set ITU_TOKEN to the token copied from the registration page (without "Bearer").
"""
import os
import requests

# url="https://kepler-beta.itu.edu.tr/api/TaslakKontrolAPI/v1/" # use this url while you are testing

url="https://kepler-beta.itu.edu.tr/api/ders-kayit/v21/"     # uncomment this line when you are ready

# get this token from course enrollment page as shown in the screenshot and paste it here
token = "Bearer " + os.environ["ITU_TOKEN"] 

# write the crn numbers of the lectures you want to take. crn's should be separated by comma.
# crn_list=["11685", "13667", "14693", "13659", "13653", "13671", "13714" "13640", "11687", "11686", "11665", "11666", "11674", "11675", "11676", "10023", "10219", "12621", "12619", "10158"] 
crn_list=["30222"] 
# Done! Now you can run and test the script. 
# It should return a JSON response if you made everything correct.

crn_data={"ECRN": crn_list, "SCRN": []}
response = requests.post(url, headers={'Authorization': token}, json=crn_data)

print(response.status_code)
print(response.json())
