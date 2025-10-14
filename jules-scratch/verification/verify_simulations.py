from playwright.sync_api import Page, expect
import time

def test_simulations(page: Page):
    page.goto("http://localhost:5173")
    time.sleep(2)  # Wait for the page to load

    # Verify basic evolution simulation
    expect(page.get_by_text("Basic Evolution")).to_be_visible()
    page.screenshot(path="jules-scratch/verification/basic_evolution.png")

    # Verify resource scarcity simulation
    page.get_by_label("Simulation Type:").select_option("resource_scarcity")
    page.get_by_role("button", name="Run Simulation").click()
    time.sleep(2) # Wait for the page to load
    expect(page.get_by_text("Resource Scarcity")).to_be_visible()
    page.screenshot(path="jules-scratch/verification/resource_scarcity.png")

    # Verify predator-prey simulation
    page.get_by_label("Simulation Type:").select_option("predator_prey")
    page.get_by_role("button", name="Run Simulation").click()
    time.sleep(2) # Wait for the page to load
    expect(page.get_by_text("Predator-Prey")).to_be_visible()
    page.screenshot(path="jules-scratch/verification/predator_prey.png")