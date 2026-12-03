import { afterEach, expect, test, vi } from "vitest";

afterEach(() => {
  vi.unstubAllGlobals();
  vi.resetModules();
});

test("theme changes notify subscribers and unsubscribe stops notifications", async () => {
  const setAttribute = vi.fn();
  const style = { colorScheme: "" };
  vi.stubGlobal("window", {
    matchMedia: () => ({ matches: false, addEventListener: vi.fn() }),
  });
  vi.stubGlobal("document", { documentElement: { setAttribute, style } });
  const { getTheme, setTheme, toggleTheme, onThemeChange } = await import("./theme");
  const listener = vi.fn();
  const unsubscribe = onThemeChange(listener);
  expect(getTheme()).toBe("light");
  expect(toggleTheme()).toBe("dark");
  expect(setAttribute).toHaveBeenLastCalledWith("data-theme", "dark");
  expect(style.colorScheme).toBe("dark");
  expect(listener).toHaveBeenCalledExactlyOnceWith("dark");
  setTheme("dark");
  expect(listener).toHaveBeenCalledTimes(1);
  unsubscribe();
  toggleTheme();
  expect(listener).toHaveBeenCalledTimes(1);
});
