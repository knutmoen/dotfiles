return {
  {
    "olimorris/codecompanion.nvim",
    dependencies = {
      "nvim-lua/plenary.nvim",
      "nvim-treesitter/nvim-treesitter",
    },
    opts = {
      interactions = {
        chat = {
          adapter = "anthropic",
          tools = {
            opts = { approval_mode = "ask" },
            tools = {
              insert_edit_into_file = {
                opts = {
                  require_approval_before = { buffer = true, file = true },
                  require_confirmation_after = true,
                },
              },
            },
          },
        },
        inline = { adapter = "anthropic" },
        cmd = { adapter = "anthropic" },
        background = { adapter = "anthropic" },
      },
      display = {
        action_palette = { provider = "telescope" },
        chat = { window = { layout = "vertical", position = "right", width = 0.42 } },
      },
    },
    keys = {
      { "<leader>cc", "<cmd>CodeCompanionChat Toggle<cr>", desc = "CodeCompanion: Chat" },
      { "<leader>ca", "<cmd>CodeCompanionActions<cr>", desc = "CodeCompanion: Actions" },
      { "<leader>ci", "<cmd>CodeCompanion<cr>", mode = { "n", "v" }, desc = "CodeCompanion: Inline" },
      { "<leader>cs", "<cmd>CodeCompanionChat Add<cr>", desc = "CodeCompanion: Add buffer" },
    },
  },
}
