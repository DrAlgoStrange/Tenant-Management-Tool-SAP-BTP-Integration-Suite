import requests
import json

def tenant_status():

    #creating the bearer token from odata call

    with open('cred.json','r') as data :
        token = json.load(data)
    data.close()
    base_url=token.get('base_url')
    url = f"{token.get('token_url')}/oauth/token"
    client_id=token.get('client_id')
    client_secret=token.get('client_secret')
    payload = {
        "grant_type": "client_credentials"
    }
    try:
        response = requests.post(url, data=payload, auth=(client_id, client_secret))
        if response.status_code == 200:
            print("Data posted successfully to fetch auth token!")
            auth=response.json().get('access_token')
            with open('cred.json', 'r') as f:
                data = json.load(f)
            data['bearer'] = auth 
            with open('cred.json', 'w') as f:
                json.dump(data, f, indent=4)
            print("!!credentials updated!!")
        else:
            print(f"Error posting data. Status code: {response.status_code}")
            print("Response:", response.text)

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}")


    # Extracting the package List
        
    tenant_dict={}
    url=base_url
    bearer=auth
    # csrf_url = f"{url}/api/v1/"
    # headers = {
    #     "Authorization": f"Bearer {bearer}",
    #     "X-CSRF-Token": "Fetch",
    #     "Content-Type": "application/json"
    # }
    # try:
    #     # Get CSRF token
    #     csrf_response = requests.get(csrf_url, headers=headers)
    #     csrf_token = csrf_response.headers.get('x-csrf-token')
    #     cookies = csrf_response.cookies
    #     if response.status_code == 200:
    #         print("CSRF hit successful")
    #         print(csrf_token)
    #         print(cookies)
    #     else:
    #         print(f"Error retrieving data. Status code: {response.status_code}")
    #         print("Response:", response.text)
            
    # except requests.exceptions.RequestException as e:
    #     print(f"An error occurred during the request: {e}")
    url=f"{url}/api/v1/IntegrationPackages?$format=json"
    headers = {
        "Authorization": f"Bearer {bearer}",
        "Content-Type": "application/json"
    }
    try:
        response=requests.get(url,headers=headers)
        if response.status_code == 200:
            print("Data posted successfully to /IntegrationPackages!")
            packages=response.json()
            
        else:
            print(f"Error posting data. Status code: {response.status_code}")
            print("Response:", response.text)

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}")

    response_itr=packages.get('d').get('results')
    for i in response_itr:
        tenant_dict[i.get('Id')]= dict()
    print(tenant_dict)

    # extract all integration iflow ID

    url=base_url
    
    for package in tenant_dict.keys():
        itr_url=f"{url}/api/v1/IntegrationPackages(%27{package}%27)/IntegrationDesigntimeArtifacts?$format=json"
        try:
            response=requests.get(itr_url,headers=headers)
            if response.status_code == 200:
                print(f"Data posted successfully to /IntegrationPackages(%27{package}%27)/IntegrationDesigntimeArtifacts?$format=json")
                packages=response.json()
                response_itr=packages.get('d').get('results')
                for i in response_itr:
                    tenant_dict[package][i.get('Id')]="active"
                
            else:
                print(f"Error posting data. Status code: {response.status_code}")
                print("Response:", response.text)

        except requests.exceptions.RequestException as e:
            print(f"An error occurred during the request: {e}")

    print(tenant_dict)


    #Checking the Iflow deployment sttus 
    url=base_url
    for package in tenant_dict:
        for iflow in tenant_dict[package]:
            itr_url=f"{url}/api/v1/IntegrationRuntimeArtifacts(%27{iflow}%27)?$format=json"
            try:
                response=requests.get(itr_url,headers=headers)
                if response.status_code == 200:
                    print(f"Data posted successfully to /api/v1/IntegrationRuntimeArtifacts(%27{iflow}%27)?$format=json")
                    packages=response.json()
                    if packages.get('d').get('Type')=='INTEGRATION_FLOW':
                        tenant_dict[package][iflow]=["Started", packages.get('d').get('Type')]
                    
                else:
                    tenant_dict[package][iflow]=["Stopped",""]
                    print(f"Error posting data. Status code: {response.status_code}")
                    print("Response:", response.text)

            except requests.exceptions.RequestException as e:
                print(f"An error occurred during the request: {e}")
    print(tenant_dict)
    return tenant_dict


if __name__=="__main__":
    tenant_status()