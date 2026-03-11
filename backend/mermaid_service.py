import subprocess
import os
import shutil

def get_mmdc_path():
    """Find the mmdc executable path"""
    # Try common paths
    paths_to_try = [
        "mmdc",
        "mmdc.cmd",
        r"C:\Users\anask\AppData\Roaming\npm\mmdc.cmd",
        r"C:\Users\anask\AppData\Roaming\npm\mmdc",
        shutil.which("mmdc"),
        shutil.which("mmdc.cmd")
    ]
    
    for path in paths_to_try:
        if path and os.path.exists(path) if not path.startswith("mmdc") else True:
            try:
                subprocess.run([path, "--version"], capture_output=True, timeout=5)
                return path
            except:
                continue
    
    return "mmdc.cmd"  # Default fallback

def render_mermaid(code, output_file):
    """
    Render Mermaid diagram code into a PNG image file (for PDF compatibility)

    Args:
        code (str): Mermaid diagram code
        output_file (str): Path to output file (will be converted to .png)

    Returns:
        str: Path to the generated diagram file or None if failed
    """
    if not code or not code.strip():
        return None
    
    # Ensure generated directory exists
    os.makedirs("generated", exist_ok=True)
    
    # Convert output to PNG for ReportLab compatibility
    if output_file.endswith('.svg'):
        output_file = output_file.replace('.svg', '.png')
    
    # Create temporary mermaid file
    temp_file = "generated/temp_diagram.mmd"

    # Write the mermaid code to a temporary file
    try:
        with open(temp_file, "w", encoding='utf-8') as f:
            f.write(code)
    except Exception as e:
        print(f"Error writing mermaid file: {e}")
        return None

    try:
        # Ensure output directory exists
        output_dir = os.path.dirname(output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        
        # Get mmdc path
        mmdc_path = get_mmdc_path()
        print(f"  Using mmdc: {mmdc_path}")
        
        # Run the mermaid CLI command to convert to SVG
        result = subprocess.run(
            [mmdc_path, "-i", temp_file, "-o", output_file, "-b", "transparent"],
            check=True,
            capture_output=True,
            text=True,
            timeout=60
        )

        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)

        if os.path.exists(output_file):
            print(f"✓ Diagram rendered: {output_file}")
            return output_file
        else:
            print(f"✗ Diagram file not created: {output_file}")
            return None

    except subprocess.CalledProcessError as e:
        print(f"✗ Error rendering mermaid diagram: {e}")
        print(f"  stderr: {e.stderr if hasattr(e, 'stderr') else 'N/A'}")
        # Clean up the temporary file even if there's an error
        if os.path.exists(temp_file):
            os.remove(temp_file)
        return None
    except FileNotFoundError:
        print("✗ Mermaid CLI not found. Install with: npm install -g @mermaid-js/mermaid-cli")
        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)
        return None
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        if os.path.exists(temp_file):
            os.remove(temp_file)
        return None
