RECIPE = "Midnight Brioche Donuts \u2014 makes 12. Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 8 g fine salt, 4 eggs, 120 ml warm milk, 80 g soft butter, 1 tsp vanilla. Glaze: 200 g icing sugar, 40 ml milk, 1 tsp vanilla, a pinch of salt. 1) Stir flour, sugar, yeast and salt; add eggs, milk and vanilla; knead 8 minutes. 2) Work in the butter and knead 8 more, until smooth and elastic. 3) Cover and rise 1 hour, until doubled. 4) Roll out to 1.5 cm, cut 12 rings, proof 45 minutes on floured parchment. 5) Fry in 175\u00b0C oil, 90 seconds a side, to deep gold. 6) Rest 2 minutes, dip the warm tops in glaze twice, set 10 minutes. Eat before midnight; they never see morning."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
