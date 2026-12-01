/** Write the normalized case table to a formatted, macro-free Excel workbook. */
import { readFile, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { dirname, join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const headers = [
  'Case ID', 'Module', 'Scenario', 'Priority', 'Title', 'Requirement source',
  'Preconditions', 'Test data', 'Steps', 'Expected', 'Cleanup', 'Labels', 'Design status',
];
const widths = [16, 19, 23, 10, 49, 37, 44, 39, 56, 52, 39, 30, 21];
const maxRows = 50_000;

async function loadArtifactTool() {
  const dependencyDirectory = process.env.QA_WORKBENCH_NODE_MODULES;
  if (!dependencyDirectory) return import('@oai/artifact-tool');
  const require = createRequire(join(dirname(resolve(dependencyDirectory)), 'qa-workbench-bootstrap.cjs'));
  return import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
}

function excelRowHeight(row) {
  const wrappedLines = row.map((cell, index) => cell.split('\n').reduce(
    (count, line) => count + Math.max(1, Math.ceil(line.length / Math.max(6, widths[index] - 4))), 0,
  ));
  return Math.max(32, Math.min(330, 10 + 16 * Math.max(...wrappedLines)));
}

async function main() {
  const [input, output, ...extra] = process.argv.slice(2);
  if (!input || !output || extra.length || !/\.xlsx$/i.test(output)) {
    throw new Error('Usage: node export_excel.mjs table.json output.xlsx');
  }
  const table = JSON.parse((await readFile(input, 'utf8')).replace(/^\uFEFF/, ''));
  if (table.schema !== 'qa-workbench-cases-v1' || !Array.isArray(table.columns) ||
      table.columns.length !== headers.length || headers.some((value, i) => table.columns[i] !== value) ||
      !Array.isArray(table.rows) || !table.rows.length || table.rows.length > maxRows) {
    throw new Error('Use a table created by case_exchange.py plan-to-table');
  }
  for (const [index, row] of table.rows.entries()) {
    if (!Array.isArray(row) || row.length !== headers.length ||
        row.some((cell) => typeof cell !== 'string' || cell.length > 32_767 || /[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(cell))) {
      throw new Error(`Invalid Excel text in row ${index + 2}`);
    }
  }

  const { Workbook, SpreadsheetFile } = await loadArtifactTool();
  const workbook = Workbook.create();
  const sheet = workbook.worksheets.add('Cases');
  const endRow = table.rows.length + 1;
  sheet.showGridLines = false;
  // The range API parses formula-like strings, even in a text-formatted range.
  // Stage those cells as plain text and restore their exact content in the typed model.
  const literalValues = new Map();
  const textRows = table.rows.map((row, rowIndex) => row.map((cell, columnIndex) => {
    if (!cell.startsWith('=') && !cell.startsWith("'")) return cell;
    const address = String.fromCharCode(65 + columnIndex) + (rowIndex + 2);
    literalValues.set(address, cell);
    return 'literal text';
  }));
  sheet.getRange(`A1:M${endRow}`).values = [headers, ...textRows];
  sheet.getRange('A1:M1').format = {
    fill: '#12324A', font: { bold: true, color: '#FFFFFF', size: 11 },
    wrapText: true, verticalAlignment: 'center', rowHeight: 28,
  };
  sheet.getRange(`A2:M${endRow}`).format = {
    font: { color: '#172C40', size: 10 }, wrapText: true, verticalAlignment: 'top',
  };
  for (const [index, width] of widths.entries()) {
    sheet.getRange(`${String.fromCharCode(65 + index)}1`).format.columnWidth = width;
  }
  for (const [index, row] of table.rows.entries()) {
    const line = index + 2;
    const dataRange = sheet.getRange(`A${line}:M${line}`);
    dataRange.format.rowHeight = excelRowHeight(row);
    if (index % 2 === 1) dataRange.format.fill = '#EDF4F8';
    if (row[12] === 'review_required') sheet.getRange(`M${line}`).format.fill = '#FFF2D3';
  }
  sheet.freezePanes.freezeRows(1);
  let exportBook = workbook;
  if (literalValues.size) {
    const model = workbook.toProto();
    for (const row of model.sheets[0].rows) {
      for (const cell of row.cells) {
        if (literalValues.has(cell.address)) cell.value = literalValues.get(cell.address);
      }
    }
    exportBook = Workbook.load(model);
  }
  const file = await SpreadsheetFile.exportXlsx(exportBook);
  await writeFile(output, file.data, { flag: 'wx' });
  console.log(`Exported ${table.rows.length} case(s) to ${resolve(output)}`);
}

main().catch((error) => {
  console.error(`case-exchange: ${error.message}`);
  process.exitCode = 1;
});
