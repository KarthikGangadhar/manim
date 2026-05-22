from manimlib import *

# HOW TO RUN:
#   Interactive:  .venv/bin/manimgl my_scenes.py <SceneName>
#   With audio:   .venv/bin/manimgl my_scenes.py <SceneName> -o
#   Generate narration first: .venv/bin/python3.11 generate_narration.py


class HelloWorld(Scene):
    def construct(self):
        title = Text("Hello, Manim!", font_size=72)
        subtitle = Text("Let's animate some math.", font_size=36)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title))
        self.wait(0.5)
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))


class BouncingBall(Scene):
    def construct(self):
        floor = Line(LEFT * 7, RIGHT * 7, color=GREY)
        floor.move_to(DOWN * 3)
        self.add(floor)
        ball = Circle(radius=0.4, color=BLUE)
        ball.set_fill(BLUE, opacity=0.9)
        ball.move_to(UP * 3)
        self.add(ball)
        floor_y = -2.6
        for peak in [3.0, 1.8, 1.0, 0.5, 0.2]:
            self.play(ball.animate.move_to([0, floor_y, 0]), rate_func=rush_into, run_time=0.4)
            self.play(ball.animate.stretch(1.5, 0).stretch(0.6, 1), run_time=0.07)
            self.play(
                ball.animate.stretch(1/1.5, 0).stretch(1/0.6, 1).move_to([0, floor_y + peak, 0]),
                rate_func=rush_from, run_time=0.4,
            )
        self.play(ball.animate.move_to([0, floor_y, 0]), rate_func=rush_into, run_time=0.25)
        self.play(ball.animate.stretch(1.4, 0).stretch(0.7, 1), run_time=0.07)
        self.play(ball.animate.stretch(1/1.4, 0).stretch(1/0.7, 1), run_time=0.15)
        self.wait(1)


class PythagoreanTheorem(Scene):
    def construct(self):
        A, B, C = DOWN*2+LEFT*3, DOWN*2, UP*1
        triangle = Polygon(A, B, C, color=WHITE)
        label_a = Text("a=3", font_size=28, color=RED).move_to((A+B)/2+DOWN*0.4)
        label_b = Text("b=4", font_size=28, color=GREEN).move_to((B+C)/2+RIGHT*0.5)
        label_c = Text("c=5", font_size=28, color=YELLOW).move_to((A+C)/2+LEFT*0.6)
        right_angle = Square(side_length=0.25, color=WHITE).move_to(B+UP*0.125+LEFT*0.125)
        formula = Tex("a^2 + b^2 = c^2", font_size=56).to_edge(UP)
        values  = Tex("3^2 + 4^2 = 5^2", font_size=48, color=YELLOW).next_to(formula, DOWN, buff=0.4)
        result  = Tex("9 + 16 = 25", font_size=48, color=GREEN).next_to(values, DOWN, buff=0.3)
        self.play(Write(formula))
        self.play(ShowCreation(triangle), run_time=1.5)
        self.play(ShowCreation(right_angle))
        self.play(FadeIn(label_a), FadeIn(label_b), FadeIn(label_c))
        self.wait(0.5)
        self.play(Write(values))
        self.wait(0.5)
        self.play(Write(result))
        self.wait(2)


class SineWave(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-0.5, 4*PI, PI], y_range=[-1.5, 1.5, 0.5],
            axis_config={"include_tip": True},
        )
        axes.add_coordinate_labels(font_size=20)
        graph = axes.get_graph(np.sin, color=BLUE, x_range=[0, 4*PI])
        label = axes.get_graph_label(axes.get_graph(np.sin), label=Tex("\\sin(x)"), x=2)
        dot = Dot(color=YELLOW).move_to(axes.i2gp(0, graph))
        self.play(Write(axes), run_time=1.5)
        self.play(ShowCreation(graph), run_time=2)
        self.play(FadeIn(label))
        self.add(dot)
        self.play(MoveAlongPath(dot, graph), run_time=4, rate_func=linear)
        self.wait(1)


# ── Geometric Series  ∑(1/2)ⁿ = 2  ──────────────────────────────────────────
class GeometricSeries(Scene):
    def construct(self):
        title = Tex(
            "\\sum_{n=0}^{\\infty} \\left(\\frac{1}{2}\\right)^n = 2", font_size=44,
        ).to_edge(UP, buff=0.4)

        self.add_sound("geo_intro", time_offset=0)
        self.play(Write(title))
        self.wait(0.4)

        sum_label = Tex("S = 0", font_size=32, color=YELLOW).next_to(title, DOWN, buff=0.35)
        self.play(Write(sum_label))

        rect_width, rect_height = 8.0, 2.8
        rect_center = DOWN * 1.2
        outline = Rectangle(width=rect_width, height=rect_height, color=WHITE, stroke_width=2)
        outline.move_to(rect_center)
        self.play(ShowCreation(outline))

        colors = [BLUE, GREEN, RED, YELLOW_E, PURPLE, TEAL, ORANGE, MAROON]
        left_edge, current_width, partial_sum = rect_center[0] - rect_width/2, rect_width, 0

        for n in range(8):
            partial_sum  += (0.5)**n
            box_width     = current_width / 2
            box = Rectangle(
                width=box_width, height=rect_height,
                fill_color=colors[n % len(colors)], fill_opacity=0.65,
                stroke_color=WHITE, stroke_width=1,
            )
            box.move_to([left_edge + box_width/2, rect_center[1], 0])
            box_anims = [FadeIn(box)]
            if n <= 4:
                inner = Tex(f"\\frac{{1}}{{2^{{{n}}}}}", font_size=max(12, 30-n*5), color=WHITE)
                inner.move_to(box.get_center())
                box_anims.append(Write(inner))
            new_sum = Tex(
                f"S_{{{'{'}{n}{'}'}}} = {partial_sum:.4f}".rstrip("0").rstrip("."),
                font_size=32, color=YELLOW,
            ).next_to(title, DOWN, buff=0.35)
            self.play(*box_anims, FadeTransform(sum_label, new_sum), run_time=0.55)
            sum_label, left_edge, current_width = new_sum, left_edge+box_width, box_width

        self.add_sound("geo_converge", time_offset=0)
        converge = Tex("\\rightarrow\\ 2 \\text{ as } N \\to \\infty", font_size=34, color=GREEN)
        converge.next_to(sum_label, RIGHT, buff=0.4)
        self.play(Write(converge))
        self.wait(5)


# ── Basel Problem  ∑1/n² = π²/6  ─────────────────────────────────────────────
class BaselProblem(Scene):
    def construct(self):
        title = Tex(
            "\\sum_{n=1}^{\\infty} \\frac{1}{n^2} = \\frac{\\pi^2}{6}", font_size=48,
        ).to_edge(UP)

        self.add_sound("basel_intro", time_offset=0)
        self.play(Write(title))
        self.wait(0.5)

        axes = Axes(
            x_range=[0, 16, 1], y_range=[0, 2.2, 0.5],
            width=10, height=5, axis_config={"include_tip": False},
        )
        axes.to_edge(DOWN, buff=0.5)
        x_label = Tex("N", font_size=28).next_to(axes, RIGHT, buff=0.2)
        target = (PI**2) / 6
        target_line  = axes.get_graph(lambda x: target, color=RED, x_range=[0, 15])
        target_label = Tex("\\frac{\\pi^2}{6} \\approx 1.6449", font_size=26, color=RED)
        target_label.next_to(target_line, UP, buff=0.1)

        self.play(ShowCreation(axes), Write(x_label))
        self.play(ShowCreation(target_line), Write(target_label))
        self.wait(0.3)

        partial_sum, prev_point, sum_label = 0, None, None
        for n in range(1, 16):
            partial_sum += 1/(n**2)
            point = axes.c2p(n, partial_sum)
            dot   = Dot(point, color=BLUE, radius=0.07)
            new_sum_label = Tex(
                f"S_{{{'{'}{n}{'}'}}} = {partial_sum:.4f}", font_size=28, color=BLUE,
            ).to_corner(DR, buff=0.5)
            anims = [FadeIn(dot, scale=1.5)]
            if prev_point is not None:
                anims.append(ShowCreation(Line(prev_point, point, color=BLUE_D, stroke_width=2)))
            anims.append(FadeTransform(sum_label, new_sum_label) if sum_label else Write(new_sum_label))
            self.play(*anims, run_time=0.35)
            prev_point, sum_label = point, new_sum_label

        self.add_sound("basel_converge", time_offset=0)
        converge = Tex("\\text{Converges to } \\frac{\\pi^2}{6}!", font_size=36, color=GREEN)
        converge.next_to(title, DOWN, buff=0.3)
        self.play(Write(converge))
        self.wait(6)


# ── Leibniz  1−1/3+1/5−⋯ = π/4  ─────────────────────────────────────────────
class LeibnizPi(Scene):
    def construct(self):
        title = Tex(
            "1 - \\frac{1}{3} + \\frac{1}{5} - \\frac{1}{7} + \\cdots = \\frac{\\pi}{4}",
            font_size=40,
        ).to_edge(UP, buff=0.35)

        self.add_sound("leibniz_intro", time_offset=0)
        self.play(Write(title))
        self.wait(0.5)

        # ── number line sits in the lower half of the screen ──────────────────
        nl = NumberLine(
            x_range=[0, 1.2, 0.25], width=9, include_numbers=True,
            decimal_number_config={"num_decimal_places": 2, "font_size": 22},
        )
        nl.move_to(DOWN * 1.5)

        # π/4 target: dashed line + label clearly BELOW the number line
        target_tick  = nl.n2p(PI / 4)
        target_line  = DashedLine(target_tick + DOWN * 0.55, target_tick + UP * 0.55, color=RED, stroke_width=2)
        target_label = Tex("\\frac{\\pi}{4} \\approx 0.785", font_size=26, color=RED)
        target_label.next_to(target_tick + DOWN * 0.55, DOWN, buff=0.15)

        self.play(ShowCreation(nl))
        self.play(ShowCreation(target_line), Write(target_label))
        self.wait(0.3)

        # ── label rows: fixed positions, well above the number line ───────────
        # Row 1 (top): "Adding term: ±1/(2k+1)"   — left-anchored
        # Row 2:       "Partial sum S_k = value"   — right-anchored
        row1_pos = nl.get_center() + UP * 1.7 + LEFT * 3
        row2_pos = nl.get_center() + UP * 1.1 + LEFT * 3

        partial, term_label, sum_label = 0, None, None
        dot = Dot(nl.n2p(0), color=TEAL_B, radius=0.13)
        self.add(dot)

        for k in range(15):
            sign     = (-1) ** k
            partial += sign / (2 * k + 1)
            new_pos  = nl.n2p(max(0.0, min(1.18, partial)))

            term_str = ("1" if k == 0 else
                        f"+ \\frac{{1}}{{{2*k+1}}}" if sign > 0 else
                        f"- \\frac{{1}}{{{2*k+1}}}")
            new_term = Tex(
                f"\\text{{Term: }}\\, {term_str}",
                font_size=30,
                color=GREEN if sign > 0 else ORANGE,
            ).move_to(row1_pos, aligned_edge=LEFT)

            new_sum = Tex(
                f"S_{{{k+1}}} = {partial:.5f}",
                font_size=28,
                color=BLUE_B,
            ).move_to(row2_pos, aligned_edge=LEFT)

            anims = [dot.animate.move_to(new_pos)]
            anims.append(FadeTransform(term_label, new_term) if term_label else Write(new_term))
            anims.append(FadeTransform(sum_label,  new_sum)  if sum_label  else Write(new_sum))
            self.play(*anims, run_time=0.5)
            term_label, sum_label = new_term, new_sum

        # ── final convergence callout ──────────────────────────────────────────
        self.add_sound("leibniz_converge", time_offset=0)
        converge = Tex(
            "\\text{Converges to}\\ \\frac{\\pi}{4} \\approx 0.7854",
            font_size=30, color=GREEN,
        ).next_to(title, DOWN, buff=0.3)
        self.play(Write(converge))

        # Flash the target dashed line to highlight the answer
        self.play(target_line.animate.set_color(YELLOW).set_stroke(width=4), run_time=0.4)
        self.play(target_line.animate.set_color(RED).set_stroke(width=2),   run_time=0.4)
        self.play(target_line.animate.set_color(YELLOW).set_stroke(width=4), run_time=0.4)
        self.play(target_line.animate.set_color(RED).set_stroke(width=2),   run_time=0.4)
        self.wait(4)


# ── Fourier Series — square wave  ─────────────────────────────────────────────
class FourierSeries(Scene):
    def construct(self):
        title = Tex(
            "f(x) = \\frac{4}{\\pi}\\sum_{n=1,3,5,...}^{\\infty} \\frac{\\sin(nx)}{n}",
            font_size=38,
        ).to_edge(UP)

        self.add_sound("fourier_intro", time_offset=0)
        self.play(Write(title))
        self.wait(0.5)

        axes = Axes(
            x_range=[-PI, PI, PI/2], y_range=[-1.5, 1.5, 0.5],
            width=10, height=5, axis_config={"include_tip": False},
        )
        axes.to_edge(DOWN, buff=0.6)
        self.play(ShowCreation(axes))

        square = axes.get_graph(
            lambda x: np.sign(np.sin(x)), color=GREY,
            x_range=[-PI+0.001, PI-0.001],
        )
        self.play(ShowCreation(square), run_time=1)
        self.wait(0.5)

        narration_at  = {1: "fourier_n1", 3: "fourier_n3", 7: "fourier_n7", 39: "fourier_n39"}
        harmonics     = [1, 3, 5, 7, 9, 19, 39]
        current_graph = None
        term_label    = None

        for i, N in enumerate(harmonics):
            if N in narration_at:
                self.add_sound(narration_at[N], time_offset=0)

            def fourier_approx(x, n=N):
                return sum((4/PI)*np.sin(k*x)/k for k in range(1, n+1, 2))

            new_graph = axes.get_graph(
                fourier_approx,
                color=color_gradient([BLUE, GREEN, YELLOW], len(harmonics))[i],
                x_range=[-PI+0.001, PI-0.001],
            )
            new_label = Tex(
                f"N = {N} \\text{{ term{'s' if N>1 else ''}}}", font_size=30, color=YELLOW,
            ).to_corner(DR, buff=0.5)

            anims = []
            if current_graph: anims.append(FadeOut(current_graph))
            anims.append(FadeTransform(term_label, new_label) if term_label else Write(new_label))
            anims.append(ShowCreation(new_graph))
            self.play(*anims, run_time=0.9)
            self.wait(1.5 if N in narration_at else 0.3)
            current_graph, term_label = new_graph, new_label

        self.wait(3)
