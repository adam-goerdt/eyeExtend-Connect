
# Forescout eyeExtend Connect App for RedSeal
Forescout eyeExtend Connect App for RedSeal README.md

### Contact Information  

All eyeExtend Connect Apps posted here are community contributed and community supported. These Apps are not supported by the Forescout Customer Support team.

For questions of feedback, please send us an email below:

**[connect-app-help@forescout.com](mailto:connect-app-help@forescout.com)**

### Forescout Documentation Portal

To access Forescout documentation, please refer to [https://docs.forescout.com/](https://docs.forescout.com/)

## About the eyeExtend Connect App for RedSeal

The Connect App for [RedSeal](https://www.redseal.net) provides an interface for the eyeSight Platform to communicate with RedSeal.

### Properties

Property                      | Type       | Label         | Description
----------------------------- | ---------- | --------------| ---------------------------------
`tbd`                         | String     | TBD           | TBD

### Scripts

Script          | Function
--------------- | -----------------------------
redseal_test.py    | Test Script, will return device attributes from RedSeal

## Requirements

- Forescout CounterACT 8.3 or higher
- Forescout eyeExtend Connect Module 2.1 (Connect Plugin 2.0.0) or higher

## Configuration

The RedSeal Connect App requires API access to RedSeal.

Below are descriptions for each field:

## Installing the Connect App for RedSeal

Verify the Forescout eyeExtend Connect module is installed and running under **Tools** > **Options** > **Modules**.

Next, import the Connect App for RedSeal and add a system description.

### Import the RedSeal App

1. Go to **Tools** > **Options** > **Connect**.
2. In the App Configuration tab of the **Connect** pane, click **Import**.
3. Apps that can be imported are in .zip or .eca format. Select the RedSeal App file and click **Import**.
4. Select **Close** when the import has finished. A blank **System Description** dialog box opens. 

### Add a System Description
To configure the App, you add a system description to define the connection to RedSeal. To add the system description:

1. Once the RedSeal App is imported, the **System Description** dialog box opens. It is initially blank and only the **Add** and **Import** buttons are enabled.
2. Click **Add**.
3. Configure the RedSeal App. 

## Configuring the Connect App for RedSeal

There are two system panels provided with the App that must be configured.

### RedSeal Connection Panel

Below are descriptions for each field:

Field                            | Description
-------------------------------- | ------------------------------------------
URL                              | The URL of RedSeal instance
User Name                        | The Username configured in RedSeal with API access
Password                         | The Password api user
Validate Server Certificate      | If checked, eyeSight will validate the RedSeal certificate

### Test button

- Test is enabled by default.

### Refreshing Discovery of Hosts and RedSeal Attributes

Use the refresh button to manually poll RedSeal for device updates.