from datetime import timedelta

import pytest
from django.utils import timezone

from .match_point_handler import get_scorecard_url
from .models import Fixture, Tournament

SCORECARD_URL = "https://www.espncricinfo.com/ci/engine/match/1384424.html"
OTHER_DAY_URL = "https://www.espncricinfo.com/ci/engine/match/1384425.html"


@pytest.mark.django_db
def test_get_scorecard_url_returns_urls_for_the_given_date():
    match_day = timezone.localdate() - timedelta(days=1)
    tournament = Tournament.objects.create(tournament_name="BPL 2023")
    Fixture.objects.create(match_date=match_day, scorecard_url=SCORECARD_URL, tournament_name=tournament)
    Fixture.objects.create(
        match_date=match_day - timedelta(days=1), scorecard_url=OTHER_DAY_URL, tournament_name=tournament
    )

    result = get_scorecard_url(match_day)

    assert result == [SCORECARD_URL]


@pytest.mark.django_db
def test_get_scorecard_url_returns_empty_list_when_no_fixture_matches():
    match_day = timezone.localdate() - timedelta(days=1)

    result = get_scorecard_url(match_day)

    assert result == []
