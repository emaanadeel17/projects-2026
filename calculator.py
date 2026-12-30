import tkinter as tk


class CalcApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Simple Calc")
    self.root.geometry("300x400")
    self.root.config(bg="#222")

    self.current_val = ""

    # screens box
    self.screen = tk.Entry(
        root, font=("Courier", 18, "bold"), justify="right", bg="#fff", bd=5
    )
    self.screen.grid(
        row=0, column=0, columnspan=4, padx=10, pady=15, ipady=10, sticky="nsew"
    )

    # all the buttons should have this layout
    keys = [
        ("C", 1, 0),
        ("(", 1, 1),
        (")", 1, 2),
        ("/", 1, 3),
        ("7", 2, 0),
        ("8", 2, 1),
        ("9", 2, 2),
        ("*", 2, 3),
        ("4", 3, 0),
        ("5", 3, 1),
        ("6", 3, 2),
        ("-", 3, 3),
        ("1", 4, 0),
        ("2", 4, 1),
        ("3", 4, 2),
        ("+", 4, 3),
        ("0", 5, 0),
        (".", 5, 1),
        ("=", 5, 2),
    ]

    for text, r, c in keys:
      span = 2 if text == "=" else 1


      color = "#ddd"
      if text in ["/", "*", "-", "+", "="]:
        color = "#f90"
      elif text == "C":
        color = "#ff5555"

      b = tk.Button(
          root,
          text=text,
          font=("Arial", 14),
          bg=color,
          command=lambda t=text: self.click(t),
      )
      b.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=2, pady=2)

    # make grid resize nice
    for i in range(6):
      root.grid_rowconfigure(i, weight=1)
    for j in range(4):
      root.grid_columnconfigure(j, weight=1)

  def click(self, char):
    if char == "C":
      self.current_val = ""
    elif char == "=":
      try:
        ans = str(eval(self.current_val))
        self.current_val = ans
      except:
        self.current_val = "Error"
    else:
      # double decimals shouldnt interfere
      if char == ".":
        parts = (
            self.current_val.replace("+", " ")
            .replace("-", " ")
            .replace("*", " ")
            .replace("/", " ")
            .split()
        )
        if parts and "." in parts[-1]:
          return
      self.current_val += str(char)

    self.screen.delete(0, tk.END)
    self.screen.insert(0, self.current_val)
    if self.current_val == "Error":
      self.current_val = ""


if __name__ == "__main__":
  root = tk.Tk()
  app = CalcApp(root)
  root.mainloop()