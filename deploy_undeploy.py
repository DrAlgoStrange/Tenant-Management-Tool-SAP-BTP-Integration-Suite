import json 
import requests


def start_stop_iflow(operation : str ,iflow_list: list):
    with open('cred.json','r') as data :
        credentials= json.load(data)
    data.close()
    base_url = credentials.get('base_url')
    bearer = credentials.get('bearer')
    headers = {
        "Authorization": f"Bearer {bearer}",
        "Content-Type": "application/json"
    }
    if operation=='start':
        started=[]
        manual_start=[]
        for i in iflow_list:
            url=f"{base_url}/api/v1/DeployIntegrationDesigntimeArtifact?Version='active'&Id='{i}'"
            try:
                response = requests.post(url,headers=headers)
                if response.status_code == 200 or response.status_code == 202:
                    print(f"iflow {i} started Successfully!!")
                    started.append([i,response.text.strip()])
                else:
                    print(f"iflow {i} Cannot be Started needs manual deployment")
                    manual_start.append(i)

            except requests.exceptions.RequestException as e:
                print(f"An error occurred during the request: {e}")

    else:
        started=[]
        manual_start=[]
        for i in iflow_list:
            url=f"{base_url}/api/v1/IntegrationRuntimeArtifacts(%27{i}%27)"
            try:
                response = requests.delete(url,headers=headers)
                if response.status_code == 200 or response.status_code == 202:
                    print(f"iflow {i} Stopped Successfully!!")
                    started.append(i)
                else:
                    print(f"iflow {i} Cannot be Stopped needs manual undeployment")
                    manual_start.append(i)

            except requests.exceptions.RequestException as e:
                print(f"An error occurred during the request: {e}")
    print(manual_start)
    print(started)
    return manual_start,started


if __name__=="__main__":
    start_stop_iflow(operation="start",iflow_list=['test_flow_1','test_flow_2','test_flow_3','test_flow_4'])
