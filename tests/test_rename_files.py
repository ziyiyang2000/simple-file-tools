from rename_files import main, rename_files


def test_adds_prefix(tmp_path):
    (tmp_path / "notes.txt").write_text("notes")
    results = rename_files(tmp_path, "prefix_")
    assert results == ["notes.txt -> prefix_notes.txt"]
    assert (tmp_path / "prefix_notes.txt").read_text() == "notes"
    assert not (tmp_path / "notes.txt").exists()


def test_does_not_prefix_twice_or_lose_existing_prefixed_file(tmp_path):
    (tmp_path / "prefix_notes.txt").write_text("kept")
    (tmp_path / "notes.txt").write_text("new")

    results = rename_files(tmp_path, "prefix_")
    assert results == ["notes.txt -> prefix_notes-1.txt"]
    assert (tmp_path / "prefix_notes.txt").read_text() == "kept"
    assert (tmp_path / "prefix_notes-1.txt").read_text() == "new"
    assert not (tmp_path / "prefix_prefix_notes.txt").exists()


def test_dry_run_does_not_rename(tmp_path):
    (tmp_path / "a.txt").write_text("a")
    results = rename_files(tmp_path, "p_", dry_run=True)
    assert results == ["[DRY] a.txt -> p_a.txt"]
    assert (tmp_path / "a.txt").exists()
    assert not (tmp_path / "p_a.txt").exists()


def test_skips_dotfiles_and_rejects_path_prefix(tmp_path):
    (tmp_path / ".secret").write_text("s")
    (tmp_path / "ok.txt").write_text("o")
    results = rename_files(tmp_path, "x_")
    assert results == ["ok.txt -> x_ok.txt"]
    assert (tmp_path / ".secret").exists()

    try:
        rename_files(tmp_path, "../x")
    except ValueError as exc:
        assert "path separators" in str(exc)
    else:
        raise AssertionError("expected ValueError")


def test_invalid_directory_exits_nonzero(capsys):
    assert main(["/no/such/dir", "prefix_"]) == 1
    assert "not a directory" in capsys.readouterr().err
