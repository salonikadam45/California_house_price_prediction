### California_house_price_prediction

house price prediction using linear regression

### Software and tools requirements

1. [Github Account](https://github.com)
2. [VS code IDE](https://code.visualstudio.com/)
3. [Heroku Account](https://heroku.com)
4. [GitCLI](https://git-scm.com/book/en/v2/getting-Started-The-Command-Line)


Create a new environment for project

```
conda create -p venv python==3.7 -y
```

Check working of model using Postman
```
POST:http://127.0.0.1:5000/predict_api
{
    "data":{
        "MedInc":8.784,
        "HouseAge":32,
        "AveRooms":4.987,
        "AveBedrms":2.091,
        "Population":3200,
        "AveOccup":3.043,
        "Latitude":37.85,
        "Longitude":-122.24
    }
}
```