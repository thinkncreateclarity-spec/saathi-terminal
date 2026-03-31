from saathi_terminal.__main__ import main

def test_main_runs(capsys=None):
    # Allow running with or without pytest's capsys
    if capsys is None:
        main()
        return
    main()
    captured = capsys.readouterr()
    assert "Saathi Terminal is alive." in captured.out
