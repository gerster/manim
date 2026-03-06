from manim import *


class DemoVisualization(Scene):
    def construct(self):
        # Title
        title = Text("Manim Demo", font_size=60, color=BLUE)
        subtitle = Text("gerster/manim fork", font_size=28, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), FadeIn(subtitle, shift=UP))
        self.wait(0.5)
        self.play(FadeOut(subtitle), title.animate.to_edge(UP).scale(0.6))

        # --- 1. Geometric shapes ---
        circle = Circle(radius=1, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=1.8, color=GREEN, fill_opacity=0.3)
        triangle = Triangle(color=RED, fill_opacity=0.3).scale(1.2)

        shapes = VGroup(circle, square, triangle).arrange(RIGHT, buff=0.8)
        labels = VGroup(
            Text("Circle", font_size=22).next_to(circle, DOWN),
            Text("Square", font_size=22).next_to(square, DOWN),
            Text("Triangle", font_size=22).next_to(triangle, DOWN),
        )

        self.play(LaggedStart(*[GrowFromCenter(s) for s in shapes], lag_ratio=0.3))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.3))
        self.wait(0.5)
        self.play(FadeOut(shapes), FadeOut(labels))

        # --- 2. Function graph ---
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1.5, 1.5, 0.5],
            x_length=8,
            y_length=4,
        )
        axes_label = axes.get_axis_labels(x_label=Text("x", font_size=24), y_label=Text("y", font_size=24))

        sine_curve = axes.plot(lambda x: np.sin(x), color=YELLOW)
        cosine_curve = axes.plot(lambda x: np.cos(x), color=ORANGE)

        sine_label = Text("sin(x)", font_size=22, color=YELLOW).next_to(sine_curve.get_end(), UP)
        cos_label = Text("cos(x)", font_size=22, color=ORANGE).next_to(cosine_curve.get_end(), DOWN)

        self.play(Create(axes), Write(axes_label))
        self.play(Create(sine_curve), run_time=1.5)
        self.play(Create(cosine_curve), run_time=1.5)
        self.play(Write(sine_label), Write(cos_label))
        self.wait(0.5)
        self.play(FadeOut(axes, axes_label, sine_curve, cosine_curve, sine_label, cos_label))

        # --- 3. Transformations ---
        morph_text = Text("Transformations", font_size=36, color=PURPLE).shift(UP * 2.5)
        self.play(FadeIn(morph_text))

        blob = Circle(radius=1.2, color=TEAL, fill_opacity=0.5)
        self.play(GrowFromCenter(blob))
        self.play(Transform(blob, Square(side_length=2, color=PINK, fill_opacity=0.5)))
        self.play(Transform(blob, Star(outer_radius=1.3, color=YELLOW, fill_opacity=0.5)))
        self.play(FadeOut(blob, morph_text))

        # --- Outro ---
        outro = Text("Made with Manim", font_size=48, color=WHITE)
        self.play(Write(outro))
        self.play(outro.animate.set_color(BLUE_B).scale(1.1))
        self.wait(1)
        self.play(FadeOut(outro, title))
