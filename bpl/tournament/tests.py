from datetime import timedelta

import pytest
from django.utils import timezone

from .match_point_handler import get_scorecard_url
from .models import Fixture, Tournament

SCORECARD_URL = "https://www.espncricinfo.com/ci/engine/match/1384424.html"
SECOND_SCORECARD_URL = "https://www.espncricinfo.com/ci/engine/match/1384426.html"
DAY_BEFORE_URL = "https://www.espncricinfo.com/ci/engine/match/1384425.html"
DAY_AFTER_URL = "https://www.espncricinfo.com/ci/engine/match/1384427.html"


@pytest.mark.django_db
def test_get_scorecard_url_returns_urls_for_the_given_date():
    match_day = timezone.localdate() - timedelta(days=1)
    tournament = Tournament.objects.create(tournament_name="BPL 2023")
    fixtures = [
        (match_day, SCORECARD_URL),
        (match_day, SECOND_SCORECARD_URL),
        (match_day - timedelta(days=1), DAY_BEFORE_URL),
        (match_day + timedelta(days=1), DAY_AFTER_URL),
    ]
    for match_date, scorecard_url in fixtures:
        Fixture.objects.create(match_date=match_date, scorecard_url=scorecard_url, tournament_name=tournament)

    result = get_scorecard_url(match_day)

    assert sorted(result) == sorted([SCORECARD_URL, SECOND_SCORECARD_URL])


@pytest.mark.django_db
def test_get_scorecard_url_returns_empty_list_when_no_fixture_matches():
    match_day = timezone.localdate() - timedelta(days=1)

    result = get_scorecard_url(match_day)

    assert result == []
