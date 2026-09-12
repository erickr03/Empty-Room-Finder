import requests
# must download requests
def get_subjects():
    url = "https://generalssb-prod.ec.njit.edu/BannerExtensibility/internalPb/virtualDomains.stuRegCrseSchedSubjList?MjQ%3DbWF4=Mjg%3DMTUw&NDc%3Db2Zmc2V0=OA%3D%3DMA%3D%3D&NTY%3DdGVybQ%3D%3D=OTc%3DMjAyNjkw&OTE%3DYXR0cg%3D%3D=Mzk%3D&encoded=true"

    response = requests.get(url)

    data = response.json()

    subjects = [item["SUBJECT"] for item in data]
    return subjects

    