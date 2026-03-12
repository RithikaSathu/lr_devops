from model import train_model, predict

def test_prediction():

    model = train_model()

    result = predict(model,6)

    assert round(result) == 12


def test_prediction_two():

    model = train_model()

    result = predict(model,3)

    assert round(result) == 6