from manim import *
config.pixel_height = 1920
config.pixel_width = 1080



class projectone(Scene):
    def construct(self):

        Text.set_default(color="#fcb1dc")
        MathTex.set_default(color="#fcb1dc")

        PASTEL_PINK = "#fcb1dc"
        ELEC_VIOLET = "#8c00ff"
        NEON_MAGENTA = "#ff00dd"
        NEON_CYAN = "#00fff7"
        

        viral=Text("VIRAL !").set_color(RED_E)
        self.add(viral)
        equation = MathTex(
            r"\left| \frac{120}{\pi^3} \int_{0}^{\pi} \frac{x^2 \sin x \cos x}{\sin^4 x + \cos^4 x} \, dx \right| =   ?"
        )
        viral.move_to(UP*6)

        self.total_time = 0
        def blink_update(mob, dt):
            self.total_time += dt
            # Speed factor: higher number = faster blink
            speed = 10
            # Math: sin goes from -1 to 1. We map it to 0 to 1.
            opacity = (np.sin(self.total_time * speed) + 1) / 2
            mob.set_opacity(opacity)

        # 3. Attach the updater
        viral.add_updater(blink_update)

        
        box = RoundedRectangle(
                corner_radius=0.2,
                height= 3,
                width=9,
                fill_color="#8F00FF",
                fill_opacity=0.2,
                stroke_color="#8F00FF",
                stroke_width=2
            )
        
        
            
            # Add box instantly
        self.add(box)
        
        
        

        # Scale it up a bit to make it clear
        equation.scale(1.2)

        head=Text("JEE Mains 2024").to_edge(UP).scale(1.5)
        head.shift(UP*4)       
        head.set_stroke(width=4)
        head.set_color_by_gradient( "#ff00dd","#7b00df")

        headbox = RoundedRectangle(
            corner_radius=0.2,
            height=head.height + 0.4,
            width=head.width + 0.8,
            stroke_width=7
        )
        headbox.move_to(head.get_center())
        headbox.set_z_index(-1) # Ensure text is on top
        headbox.set_color_by_gradient("#8F00FF", "#FF00FF")

        headgroup=VGroup(head, headbox)


        self.add(headbox)

        

        # Animation: Write the equation on screen
        
        self.play(Write(equation),Write(head), run_time=2)
        self.wait(0.5)

        self.play(
            (equation.animate.scale(1.1), box.animate.scale(1.1)),
            run_time=5,
            rate_func=rate_functions.linear
        )


        self.remove(viral,equation,box)

        t0=Text("Hint").to_edge(UP).scale(1.5)
        t0.shift(UP*6)
        t0.set_stroke(width=4)
        t0.set_color_by_gradient( "#ff00dd","#7b00df")

        hint_box = RoundedRectangle(
            corner_radius=0.2,
            height=t0.height + 0.4,
            width=t0.width + 0.8,        
            stroke_width=7
        )
        hint_box.move_to(t0.get_center())
        hint_box.set_z_index(-1) # Ensure text is on top
        hint_box.set_color_by_gradient("#8F00FF", "#FF00FF")

        hint=VGroup(t0, hint_box)
        
        self.play(ReplacementTransform(headgroup, hint),run_time=0.5)


        # --- SETUP DYNAMIC ELEMENTS (Bottom Row) ---
        
        # 1. Define the Texts
        lbl1 = Tex("Kings", font_size=54)
        lbl2 = Tex("Queens", font_size=54)
        lbl3 = Tex("Kings", font_size=54)
        lbl4 = Tex("Substitution", font_size=54)
        
        # Group and position the texts first
        labels_group = VGroup(lbl1, lbl2, lbl3, lbl4).arrange(RIGHT, buff=0.8)
        labels_group.shift(DOWN*6) # Position texts, leaving room below for numbers

        # 2. Define the Numbers (positioned relative to texts)
        num1 = Tex("1", font_size=54).next_to(lbl1, DOWN, buff=0.3)
        num2 = Tex("2", font_size=54).next_to(lbl2, DOWN, buff=0.3)
        num3 = Tex("3", font_size=54).next_to(lbl3, DOWN, buff=0.3)
        num4 = Tex("4", font_size=54).next_to(lbl4, DOWN, buff=0.3)
        
        numbers_group = VGroup(num1, num2, num3, num4)

        # 3. Define the Circles (positioned around numbers)
        circles_group = VGroup()
        for num in numbers_group:
            c = Circle(color=RED, stroke_width=4)
            c.surround(num, buffer_factor=1.5)
            circles_group.add(c)


        # --- ANIMATION SEQUENCE ---

        # Step 1: Write the texts first
        self.play(Write(labels_group), run_time=1.5)
        

        # Step 2: Add the numbers below the texts and circles
        self.add((numbers_group))

        # Center "4" (Static, just for context)
        center_num = Tex("4 steps", font_size=72)
        self.add(center_num)
        

        # Step 3: Encircle only the numbers
        self.add((circles_group))
        self.wait(0.5)

        self.remove(center_num, numbers_group, circles_group)
        self.wait(0.5)

        # 3. Calculate Target Positions (The Vertical List)
        # We create a temporary group to calculate where the texts SHOULD end up
        target_group = labels_group.copy()
        target_group.arrange(DOWN, buff=2.5) # Arrange vertically with some space
        
        # Center the whole group on screen, then shift uo slightly to clear the Title
        target_group.move_to(ORIGIN).shift(UP*2)


        # 4. Define the Formulas (MathTex for Equations)
        # King's Property
        formula_kings = MathTex(
            r"\int_a^b f(x) \,dx = \int_a^b f(a+b-x) \,dx", 
            font_size=42
        )
        
        # Queen's Property (Standard form: Integral 0 to 2a becomes 2 * Integral 0 to a)
        formula_queens = MathTex(
            r"\int_0^{2a} f(x) \,dx = 2\int_0^a f(x) \,dx", 
            font_size=48
        )

        f3= MathTex(
            r"\int_a^b f(x) \,dx = \int_a^b f(a+b-x) \,dx", 
            font_size=42
        )

        f4=MathTex(
            r"\sin x = t \implies \cos x \, dx = dt", 
            font_size=48
        )
        
        # Store formulas in a list to iterate
        formulas = [formula_kings, formula_queens, f3,f4]
        created_formulas = []
        # We need a group to store the boxes created inside the loop
        all_groups = []
        boxes_group = VGroup()

        # --- MAIN LOOP ---
        for i in range(4):
            # A. PREPARE MOVEMENT & DIMMING
            animations = []
            
            # 1. Move Current Text (Ensure Opacity 1)
            animations.append(labels_group[i].animate.move_to(target_group[i]).set_opacity(1))
            
            # 2. Dim ALL other items
            for j in range(4):
                if j != i:
                    animations.append(labels_group[j].animate.set_opacity(0.25))
                    
                    if j < i:
                        animations.append(formulas[j].animate.set_opacity(0.25))
                        animations.append(boxes_group[j].animate.set_opacity(0.15))
            
            self.play(*animations, run_time=0.8)

            # B. Add Formula Instantly
            formulas[i].next_to(labels_group[i], DOWN, buff=0.3)
            self.add(formulas[i])
            
            # Create Box
            item_content = VGroup(labels_group[i], formulas[i])
            box = RoundedRectangle(
                corner_radius=0.2,
                height=item_content.height + 0.5,
                width=6.5,
                fill_color="#8F00FF",
                fill_opacity=0.2,
                stroke_color="#8F00FF",
                stroke_width=2
            )
            box.move_to(item_content.get_center())
            box.set_z_index(-1) # Behind text
            
            # Add box instantly
            self.add(box)
            boxes_group.add(box) # Track for final cleanup

             # --- NEW STEP: CHANGE TEXT COLOR TO GRADIENT ---
            # Applied instantly as soon as the box is added
            labels_group[i].set_color_by_gradient("#8F00FF", "#FF00FF")

            # Create the Combined Group for Scaling
            current_group = VGroup(box, labels_group[i], formulas[i])
            all_groups.append(current_group)

            # C. SCALE ANIMATION (The "Active Step" Effect)
            scale_animations = []
            
            # 1. Scale UP the CURRENT group (Highlight it)
            scale_animations.append(current_group.animate.scale(1.15))
            
            # 2. Scale DOWN the PREVIOUS group (if it exists)
            # This restores the previous item to its original size
            if i > 0:
                previous_group = all_groups[i-1]
                # We scale by (1 / 1.15) to mathematically reverse the previous growth
                scale_animations.append(previous_group.animate.scale(1/1.15))
            
            self.play(*scale_animations, run_time=0.6)
            
            self.wait(0.3)
        
        self.wait(0.5)

       # --- 5. FINALIZE (Strictly Ordered) ---
        
        # Step A: Explicitly SHRINK the last box (Substitution) back to normal
        # We access the last group added to the list: all_groups[-1]
        self.play(
            all_groups[-1].animate.scale(1/1.15),
            run_time=0.6
        )
        
        # Step B: Restore Opacity for everything
        restore_animations = []
        for group in all_groups:
            restore_animations.append(group.animate.set_opacity(0.2))
            
        self.play(*restore_animations, run_time=0.15)
    

        # --- 6. TRANSFORM ---
        
        all_content = VGroup(
            hint,
            labels_group,   
            *formulas,      
            boxes_group     
        )

        final_message = Text("Answer", font_size=75)
        final_message.set_stroke(width=4)
        final_message.set_color_by_gradient( "#ff00dd","#7b00df")
        final_message.center()
        fmbox = RoundedRectangle(
            corner_radius=0.2,
            height=final_message.height + 0.4,
            width=final_message.width + 0.8,
            
            stroke_width=7
        )
        fmbox.move_to(final_message.get_center())
        fmbox.set_z_index(-1) # Ensure text is on top
        fmbox.set_color_by_gradient("#8F00FF", "#FF00FF")

        fmgrp=VGroup(final_message,fmbox)
        
      #  self.remove(hint)

        self.play(
            ReplacementTransform(all_content, fmgrp),
            run_time=0.2,
        )
        self.wait(0.5)
        
      