import pytest

from havenlighting.credentials import Credentials
from havenlighting.devices.light import Light
from havenlighting.exceptions import ApiError


@pytest.fixture
def light(mocker):
    credentials = mocker.Mock(spec=Credentials)
    return Light(
        credentials,
        location_id=123,
        light_id=456,
        data={
            "lightId": 456,
            "name": "Test Light",
            "lightingStatusId": 1,
            "lightBrightnessId": 10,
            "colorId": 11,
            "patternSpeedId": 0,
        },
    )


def test_turn_on_success(light):
    light._credentials.make_request.return_value = [
        {"id": 456, "type": "Light", "success": True}
    ]

    light.turn_on()

    assert light.is_on
    light._credentials.make_request.assert_called_once_with(
        "POST", "/Commands/On", json={"id": 456, "type": "Light"}
    )


def test_turn_off_success(light):
    light._data.status = 2  # start "on"
    light._credentials.make_request.return_value = [
        {"id": 456, "type": "Light", "success": True}
    ]

    light.turn_off()

    assert not light.is_on


def test_turn_on_command_failure_raises(light):
    light._credentials.make_request.return_value = [
        {"id": 456, "type": "Light", "success": False}
    ]

    with pytest.raises(ApiError):
        light.turn_on()

    assert not light.is_on


def _make_light(mocker, **fields):
    data = {"lightId": 456, "name": "Test Light", **fields}
    return Light(mocker.Mock(spec=Credentials), location_id=123, light_id=456, data=data)


def test_controller_confirmed_on_is_on(mocker):
    # Live capture 2026-12-03: ~2s after /Commands/On, once the controller
    # confirms, the API reports lightingStatusId 3 (status "ON"), not 2.
    light = _make_light(mocker, lightingStatusId=3, status="ON")
    assert light.is_on


@pytest.mark.parametrize("status_id,status_text,expected", [
    (1, "OFF", False),
    (2, "ON", True),
    (3, "ON", True),
])
def test_is_on_from_api_status(mocker, status_id, status_text, expected):
    light = _make_light(mocker, lightingStatusId=status_id, status=status_text)
    assert light.is_on is expected
