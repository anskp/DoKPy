import subprocess
import os

def render_mermaid(code, output_file):
    """
    Render Mermaid diagram code into an image file
    
    Args:
        code (str): Mermaid diagram code
        output_file (str): Path to output file (should be .svg)
        
    Returns:
        str: Path to the generated diagram file
    """
    # Create temporary mermaid file
    temp_file = "temp_diagram.mmd"
    
    # Write the mermaid code to a temporary file
    with open(temp_file, "w") as f:
        f.write(code)
    
    try:
        # Run the mermaid CLI command to convert to SVG
        subprocess.run([
            "mmdc",
            "-i", temp_file,
            "-o", output_file
        ], check=True)
        
        # Clean up the temporary file
        os.remove(temp_file)
        
        return output_file
    except subprocess.CalledProcessError as e:
        print(f"Error rendering mermaid diagram: {e}")
        # Clean up the temporary file even if there's an error
        if os.path.exists(temp_file):
            os.remove(temp_file)
        return None
    except FileNotFoundError:
        print("Mermaid CLI not found. Please install it with: npm install -g @mermaid-js/mermaid-cli")
        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)
        return None