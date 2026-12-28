import pytest

from utils.security import validate_content_type, validate_upload_filename


@pytest.mark.parametrize("name", ["", "../x.csv", "a/b.csv", "a\\b.csv", "data.exe"])
def test_rejects_bad_filenames(name):
    with pytest.raises(ValueError):
        validate_upload_filename(name)


def test_accepts_csv_and_charset_suffix():
    assert validate_upload_filename("Data.CSV") == "Data.CSV"
    validate_content_type("text/csv; charset=utf-8")
