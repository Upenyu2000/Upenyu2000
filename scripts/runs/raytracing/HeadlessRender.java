package com.example.cs255_1;

import java.awt.image.BufferedImage;
import java.io.File;
import java.util.ArrayList;
import javax.imageio.ImageIO;
import static java.lang.Math.sqrt;

/*
 * Headless harness for Upenyu Hlangabeza's RayTracing project.
 * The pixel loop below is SphereRenderer.Render from the repository, unchanged
 * except that it writes into a BufferedImage instead of a JavaFX WritableImage,
 * so it can run without a display. The scene is Controller.createSpheres().
 */
public class HeadlessRender {
    static ArrayList<Sphere> spheres = new ArrayList<>();

    static void render(BufferedImage image) {
        int w = image.getWidth(), h = image.getHeight(), i, j;
        Vector d = new Vector(0, 0, 1);
        Vector p;
        double t, a, b, c;
        Vector v;
        Vector Light = new Vector(0, 250, -400);
        for (j = 0; j < h; j++) {
            for (i = 0; i < w; i++) {
                double closest = Double.MAX_VALUE;
                Sphere sphere1 = null;
                for (Sphere sphere : spheres) {
                    Vector o = new Vector(i - w / 2., j - h / 2., -400);
                    o.x = i - 250;
                    o.y = j - 250;
                    o.z = -200;
                    v = o.sub(sphere.getCs());
                    a = d.dot(d);
                    b = 2 * v.dot(d);
                    c = v.dot(v) - sphere.getRadius() * sphere.getRadius();
                    double disc = b * b - 4 * a * c;
                    if (disc < 0) {
                        continue;
                    } else {
                        t = (-b - sqrt(disc)) / 2 * a;
                        if (t < closest) {
                            closest = t;
                            sphere1 = sphere;
                        }
                        if (sphere1 == null) {
                            break;
                        } else {
                            p = o.add(d.mul(closest));
                            Vector Lv = Light.sub(p);
                            Lv.normalise();
                            Vector n = p.sub(sphere1.getCs());
                            n.normalise();
                            double dp = Lv.dot(n);
                            if (dp < 0) dp = 0;
                            if (dp > 1) dp = 1;
                            int r = clamp(dp * sphere1.getColour().x / 255);
                            int g = clamp(dp * sphere1.getColour().y / 255);
                            int bl = clamp(dp * sphere1.getColour().z / 255);
                            image.setRGB(i, j, (255 << 24) | (r << 16) | (g << 8) | bl);
                        }
                    }
                }
            }
        }
    }

    // JavaFX Color.color(r,g,b) takes 0..1 values; convert to 0..255 for the BufferedImage.
    static int clamp(double v) {
        if (v < 0) v = 0;
        if (v > 1) v = 1;
        return (int) Math.round(v * 255);
    }

    public static void main(String[] args) throws Exception {
        String outDir = args[0];
        int frames = Integer.parseInt(args[1]);
        // Controller.createSpheres()
        Sphere s1 = new Sphere(90, new Vector(-200, 0, 20), new Vector(200, 0, 0));
        Sphere s2 = new Sphere(50, new Vector(100, 0, 50), new Vector(0, 200, 0));
        Sphere s3 = new Sphere(50, new Vector(60, 20, 10), new Vector(200, 0, 250));
        Sphere s4 = new Sphere(50, new Vector(20, 30, 100), new Vector(0, 250, 250));
        spheres.add(s1); spheres.add(s2); spheres.add(s3); spheres.add(s4);

        BufferedImage still = new BufferedImage(500, 500, BufferedImage.TYPE_INT_ARGB);
        render(still);
        ImageIO.write(still, "png", new File(outDir, "still.png"));

        // Simulate a user dragging the sliders in the app: Sphere 1 slides along X,
        // Sphere 2 orbits in Y/Z and its radius pulses, and Sphere 4 changes colour.
        for (int f = 0; f < frames; f++) {
            double ph = 2 * Math.PI * f / frames;
            s1.setCs(new Vector(-200 + 130 * (1 - Math.cos(ph)), 0, 20));
            s2.setCs(new Vector(100, 90 * Math.sin(ph), 50 + 60 * Math.cos(ph)));
            s2.setRadius(50 + 18 * Math.sin(2 * ph));
            s4.setColour(new Vector(120 + 120 * Math.sin(ph), 250, 250 - 100 * Math.sin(ph)));
            BufferedImage img = new BufferedImage(500, 500, BufferedImage.TYPE_INT_ARGB);
            render(img);
            ImageIO.write(img, "png", new File(outDir, String.format("frame_%03d.png", f)));
        }
        System.out.println("rendered " + frames + " frames");
    }
}
