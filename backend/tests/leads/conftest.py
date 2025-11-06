from tests.leads.mocks.lead_repo_mock import get_mock_lead_repo

import pytest
from pytest_mock import MockerFixture

@pytest.fixture
def mock_lead_repo(mocker: MockerFixture):
    return get_mock_lead_repo(mocker)