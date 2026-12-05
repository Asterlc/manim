from manim import *

config.background_color = "#0f1115"
# Vertical 9:16: o Manim nao ajusta o quadro logico sozinho ao usar -r 1080,1920.
config.frame_width = 9
config.frame_height = 16


class LatexTeste(Scene):
    def construct(self):
        titulo = Text("Teste do harness", font_size=56, weight=BOLD).to_edge(UP, buff=0.6)
        formula = MathTex(r"E = mc^2", font_size=110, color=YELLOW)
        integral = MathTex(r"\int_0^1 x^2\,dx = \frac{1}{3}", font_size=80)

        chart = BarChart(
            values=[3, 5, 2, 4],
            bar_names=["A", "B", "C", "D"],
            y_range=[0, 6, 2],
            x_length=7,
            y_length=5,
            bar_colors=[BLUE, TEAL, GREEN, YELLOW],
        )
        VGroup(formula, integral, chart).arrange(DOWN, buff=0.9).next_to(titulo, DOWN, buff=1.4)

        self.play(Write(titulo), run_time=0.8)
        self.play(Write(formula), run_time=1.0)
        self.play(Write(integral), run_time=1.2)
        self.play(Create(chart), run_time=1.5)
        self.wait(0.5)
